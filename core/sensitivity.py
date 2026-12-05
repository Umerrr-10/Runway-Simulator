"""Sensitivity analysis and scenario comparison using the real simulator."""
from core.simulator import FIELDS, simulate

# param: (mode, step)  pct = percent of base value, abs = absolute amount
STEPS = {
    "mass_kg": ("pct", 10), "thrust_n": ("pct", 10), "altitude_m": ("abs", 500),
    "temp_c": ("abs", 10), "headwind_ms": ("abs", 5), "slope_pct": ("abs", 1),
    "cl_max": ("abs", 0.2), "mu_brake": ("abs", 0.1),
}


def _shift(base, key, sign):
    mode, step = STEPS[key]
    val = base[key] * (1 + sign * step / 100) if mode == "pct" else base[key] + sign * step
    lo, hi = FIELDS[key][0], FIELDS[key][1]
    return min(max(val, lo), hi)


def run_sensitivity(params):
    base = simulate(params)
    if not base["ok"]:
        return base
    b = base["results"]
    rows = []
    for key in STEPS:
        row = {"param": key, "label": FIELDS[key][3], "unit": FIELDS[key][4]}
        for tag, sign in (("low", -1), ("high", 1)):
            p = dict(base["inputs"])
            p[key] = _shift(base["inputs"], key, sign)
            r = simulate(p)["results"]
            row[f"{tag}_value"] = p[key]
            for out in ("takeoff_roll_m", "landing_dist_m"):
                row[f"{tag}_{out}"] = r[out]
                row[f"{tag}_{out}_delta"] = (
                    r[out] - b[out] if r[out] is not None and b[out] is not None else None)
        deltas = [abs(row[k]) for k in ("low_takeoff_roll_m_delta", "high_takeoff_roll_m_delta")
                  if row[k] is not None]
        row["takeoff_swing_m"] = max(deltas) if deltas else None
        rows.append(row)
    rows.sort(key=lambda r: r["takeoff_swing_m"] or 0, reverse=True)
    return {"ok": True, "baseline": b, "rows": rows}


def compare(scenarios):
    out = []
    for i, sc in enumerate(scenarios[:6]):
        sim = simulate(sc.get("params", {}))
        out.append({"name": sc.get("name") or f"Scenario {i + 1}", **sim})
    return {"ok": True, "scenarios": out}
