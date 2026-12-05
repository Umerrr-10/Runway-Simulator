"""Simplified runway performance model (NOT certified performance data).

Takeoff: numerical integration of ground acceleration until airspeed = V_LOF (1.1 x Vs).
Landing: free roll (2 s) at touchdown speed (1.15 x Vs), then braking deceleration.
Thrust is held constant and scaled by density ratio. Not modelled: rotation/air
distance, obstacle clearance, engine failure, reverse thrust, flaps schedule,
contaminated runways, crosswind, weight-dependent V-speeds beyond Vs.
"""
import math

G = 9.80665
CL_GROUND, CD_GROUND, CD_BRAKE = 0.3, 0.04, 0.08
# name: (min, max, default, label, unit)
FIELDS = {
    "mass_kg": (500, 600000, 70000, "Aircraft mass", "kg"),
    "wing_area_m2": (5, 900, 122, "Wing area", "m²"),
    "cl_max": (1.0, 3.5, 2.2, "Max lift coefficient (CLmax)", ""),
    "thrust_n": (1000, 1500000, 240000, "Total static thrust", "N"),
    "runway_length_m": (200, 6000, 2500, "Runway length", "m"),
    "altitude_m": (-100, 5000, 0, "Airport elevation", "m"),
    "temp_c": (-40, 55, 15, "Air temperature", "°C"),
    "headwind_ms": (-15, 25, 0, "Headwind (negative = tailwind)", "m/s"),
    "slope_pct": (-3, 3, 0, "Runway slope (+ uphill)", "%"),
    "mu_roll": (0.01, 0.1, 0.02, "Rolling friction coeff.", ""),
    "mu_brake": (0.05, 0.8, 0.4, "Braking friction coeff.", ""),
    "safety_factor": (1.0, 2.0, 1.15, "Distance safety factor (your assumption)", ""),
}
ASSUMPTIONS = [
    "Simplified point-mass model; constant thrust scaled by density ratio.",
    "ISA pressure with user temperature gives air density.",
    "Liftoff at 1.1 x stall speed; touchdown at 1.15 x stall speed.",
    "Landing distance = 2 s free roll + braking (no reverse thrust, no air distance).",
    "Safety factor is a user-set margin, not a regulatory value.",
    "Results are informational only, not certified aviation performance data.",
]


def defaults():
    return {k: v[2] for k, v in FIELDS.items()}


def validate(params):
    """Return (clean_params, errors)."""
    clean, errors = {}, {}
    for k, (lo, hi, dflt, label, _) in FIELDS.items():
        raw = params.get(k, dflt)
        try:
            val = float(raw)
            if math.isnan(val) or math.isinf(val):
                raise ValueError
        except (TypeError, ValueError):
            errors[k] = f"{label} must be a number."
            continue
        if not lo <= val <= hi:
            errors[k] = f"{label} must be between {lo} and {hi}."
        clean[k] = val
    return clean, errors


def air_density(alt_m, temp_c):
    pressure = 101325 * (1 - 2.25577e-5 * alt_m) ** 5.25588
    return pressure / (287.05 * (temp_c + 273.15))


def _takeoff_roll(p, rho, vlof):
    m, S, hw = p["mass_kg"], p["wing_area_m2"], p["headwind_ms"]
    sigma, th = rho / 1.225, math.atan(p["slope_pct"] / 100)
    vg = 0.0
    s, dt = 0.0, 0.05
    for _ in range(40000):
        va = vg + hw
        if va >= vlof:
            return s
        q = 0.5 * rho * max(va, 0) ** 2 * S
        lift, drag = q * CL_GROUND, q * CD_GROUND
        a = (p["thrust_n"] * sigma - p["mu_roll"] * max(m * G * math.cos(th) - lift, 0)
             - drag) / m - G * math.sin(th)
        if a <= 1e-3 and vg < 1:
            return None  # cannot accelerate
        s += vg * dt + 0.5 * a * dt * dt
        vg = max(vg + a * dt, 0.0)
    return None


def _landing_dist(p, rho, vtd):
    m, S = p["mass_kg"], p["wing_area_m2"]
    th = math.atan(p["slope_pct"] / 100)
    vg = max(vtd - p["headwind_ms"], 0.0)
    s, dt = vg * 2.0, 0.05
    for _ in range(40000):
        if vg <= 0:
            return s
        va = max(vg + p["headwind_ms"], 0)
        q = 0.5 * rho * va ** 2 * S
        lift, drag = q * CL_GROUND, q * CD_BRAKE
        a = -(p["mu_brake"] * max(m * G * math.cos(th) - lift, 0) + drag) / m - G * math.sin(th)
        if a >= 0:
            return None  # steep downhill with no stopping
        s += vg * dt + 0.5 * a * dt * dt
        vg += a * dt
    return None


def simulate(params):
    """Run one simulation. Returns dict with 'ok', 'errors' or 'results'."""
    p, errors = validate(params)
    if errors:
        return {"ok": False, "errors": errors}
    rho = air_density(p["altitude_m"], p["temp_c"])
    vs = math.sqrt(2 * p["mass_kg"] * G / (rho * p["wing_area_m2"] * p["cl_max"]))
    vlof, vtd = 1.1 * vs, 1.15 * vs
    roll = _takeoff_roll(p, rho, vlof)
    land = _landing_dist(p, rho, vtd)
    sf, rwy = p["safety_factor"], p["runway_length_m"]
    r = {
        "air_density": rho, "density_ratio": rho / 1.225, "stall_speed_ms": vs,
        "liftoff_speed_ms": vlof, "touchdown_speed_ms": vtd,
        "takeoff_roll_m": roll, "landing_dist_m": land,
        "takeoff_required_m": roll * sf if roll is not None else None,
        "landing_required_m": land * sf if land is not None else None,
    }
    r["takeoff_margin_m"] = rwy - r["takeoff_required_m"] if roll is not None else None
    r["landing_margin_m"] = rwy - r["landing_required_m"] if land is not None else None
    margins = [m for m in (r["takeoff_margin_m"], r["landing_margin_m"]) if m is not None]
    if roll is None or land is None:
        r["status"] = "Cannot compute (no acceleration / no stopping)"
    elif all(m >= 0 for m in margins):
        r["status"] = "Within runway (model)"
    else:
        r["status"] = "Runway too short (model)"
    return {"ok": True, "inputs": p, "results": r, "assumptions": ASSUMPTIONS}
