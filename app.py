"""Runway Simulator by Umer - Flask entry point."""
from flask import Flask, jsonify, render_template, request
from config import Config
from core import ai_advisor, sensitivity, simulator

app = Flask(__name__)


def _json():
    return request.get_json(silent=True) or {}


@app.route("/")
def index():
    return render_template("index.html")


@app.get("/api/defaults")
def defaults():
    fields = {k: {"min": v[0], "max": v[1], "default": v[2], "label": v[3], "unit": v[4]}
              for k, v in simulator.FIELDS.items()}
    return jsonify({"fields": fields, "ai_configured": Config.has_key()})


@app.get("/api/profile")
def profile():
    return jsonify(ai_advisor.PROFILE)


@app.post("/api/simulate")
def simulate():
    res = simulator.simulate(_json().get("params", {}))
    return jsonify(res), (200 if res["ok"] else 400)


@app.post("/api/sensitivity")
def sens():
    res = sensitivity.run_sensitivity(_json().get("params", {}))
    return jsonify(res), (200 if res["ok"] else 400)


@app.post("/api/compare")
def compare():
    return jsonify(sensitivity.compare(_json().get("scenarios", [])))


@app.post("/api/insights")
def insights():
    d = _json()
    sim = simulator.simulate(d.get("params", {}))
    if not sim["ok"]:
        return jsonify(sim), 400
    return jsonify({"ok": True, **ai_advisor.summarize(sim, sensitivity.run_sensitivity(sim["inputs"]))})


@app.post("/api/chat")
def chat():
    d = _json()
    msg = str(d.get("message", "")).strip()[:1000]
    if not msg:
        return jsonify({"ok": False, "error": "Empty message."}), 400
    ctx = None
    if d.get("params"):
        sim = simulator.simulate(d["params"])
        if sim["ok"]:
            ctx = {"simulation": sim, "sensitivity": sensitivity.run_sensitivity(sim["inputs"])}
    return jsonify({"ok": True, **ai_advisor.chat(msg, ctx, d.get("history"))})


@app.errorhandler(Exception)
def on_error(e):
    app.logger.exception(e)
    return jsonify({"ok": False, "error": "Unexpected server error."}), 500


if __name__ == "__main__":
    app.run(debug=True)
