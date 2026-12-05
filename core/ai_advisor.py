"""Gemini integration (backend only), project/creator knowledge, and rule-based fallback."""
import json
import re
import requests
from config import Config
from core.simulator import ASSUMPTIONS, FIELDS

PORTFOLIO = "https://muhammed-umer.vercel.app/"

# Creator details, taken from the public portfolio at PORTFOLIO. Edit freely.
PROFILE = {
    "name": "Muhammad Umer",
    "title": "Data Scientist & AI/ML Engineer",
    "tagline": "Building LLM agents, NLP pipelines, and end-to-end machine learning systems.",
    "location": "Sialkot, Pakistan",
    "status": "Open to Data Science roles",
    "education": "BS Artificial Intelligence, University of Sialkot (Semester 7, in progress)",
    "summary": ("Data scientist with a strong academic foundation in AI, building end-to-end ML "
                "pipelines, statistical analysis and data-driven storytelling. Has shipped a live "
                "AI-powered web app, the AI Data Analyst Agent."),
    "exploring": ["Deep learning", "NLP & BERT", "Computer vision", "RAG systems",
                  "Model deployment", "LLM integration"],
    "also": "Also works as a social media manager / digital marketer (Fiverr) and as a real "
            "estate development advisor helping clients move from manual data processes to "
            "data-driven systems.",
    "skills": {
        "Languages & data": ["Python", "SQL", "MySQL", "Excel (advanced)", "Pandas", "NumPy"],
        "Machine learning": ["Scikit-Learn", "TensorFlow", "Keras", "PyTorch", "OpenCV", "Deep learning",
                             "Computer vision", "NLP/BERT", "RAG systems", "LLM integration"],
        "Visualization": ["Plotly", "Matplotlib", "Seaborn", "Power BI"],
        "Tools": ["Flask", "Gemini AI", "Git/GitHub", "Jupyter", "Google Colab", "VS Code", "Anaconda"],
    },
    "projects": [
        {"name": "AI Data Analyst Agent", "featured": True,
         "desc": "Upload a CSV, get an instant data profile, ask questions in plain English and get answers plus Plotly charts. Deployed publicly on Render.",
         "tech": ["Flask", "Pandas", "Plotly", "Gemini AI"],
         "url": PORTFOLIO + "projects/ai-data-analyst-agent",
         "demo": "https://data-analyst-agent-by-umer.onrender.com/"},
        {"name": "RAG Knowledge Assistant",
         "desc": "Retrieval-Augmented Generation pipeline for querying custom technical documents with context-aware answers.",
         "tech": ["Python", "RAG", "Vector DB", "LLMs", "LangChain"],
         "url": PORTFOLIO + "projects/rag-knowledge-assistant"},
        {"name": "BERT-Based NLP Text Classifier",
         "desc": "Fine-tuned transformer for multi-class sentiment and intent classification.",
         "tech": ["Python", "BERT", "NLP", "Deep Learning", "PyTorch"],
         "url": PORTFOLIO + "projects/bert-nlp-text-classifier"},
        {"name": "Action Recognition (RNN vs LSTM)",
         "desc": "Comparative study of sequential models for human action recognition on video data.",
         "tech": ["Python", "TensorFlow", "RNN", "LSTM", "OpenCV"],
         "url": PORTFOLIO + "projects/action-recognition-rnn-lstm"},
        {"name": "CNN Architecture Optimization",
         "desc": "Computer vision classification with hyperparameter tuning and model optimization.",
         "tech": ["Python", "CNN", "TensorFlow", "Computer Vision", "Keras"],
         "url": PORTFOLIO + "projects/cnn-architecture-optimization"},
    ],
    "services": [
        ("AI & ML Solutions", "ML systems from data preparation through to a working app."),
        ("NLP & LLM Pipelines", "Text classification, retrieval and LLM-backed assistants."),
        ("Computer Vision", "Image and video models with CNNs, RNNs and OpenCV."),
        ("Data Analytics", "Analysis and charts in Python, SQL, Excel and Power BI."),
        ("Model Optimization", "Hyperparameter and architecture tuning for existing models."),
    ],
    "links": {
        "Portfolio": PORTFOLIO,
        "CV (PDF)": PORTFOLIO + "Muhammad_Umer_CV.pdf",
        "GitHub": "https://github.com/Umerrr-10",
        "LinkedIn": "https://www.linkedin.com/in/muhammad-umer-7761572b2",
        "Contact page": PORTFOLIO + "contact",
        "Ask Umer AI": PORTFOLIO + "ask-umer",
    },
    "email": "um5329681@gmail.com",
    "phone_whatsapp": "+92 315 654 5745",
}


def profile_text():
    p = PROFILE
    sk = "; ".join(f"{k}: {', '.join(v)}" for k, v in p["skills"].items())
    pr = "\n".join(f"- {x['name']}: {x['desc']} Tech: {', '.join(x['tech'])}. {x['url']}"
                   + (f" Live demo: {x['demo']}" if x.get("demo") else "") for x in p["projects"])
    sv = "; ".join(f"{a} ({b})" for a, b in p["services"])
    ln = "; ".join(f"{k}: {v}" for k, v in p["links"].items())
    return (f"CREATOR: {p['name']}, {p['title']}. {p['tagline']} Location: {p['location']}. "
            f"Status: {p['status']}. Education: {p['education']}. {p['summary']} {p['also']}\n"
            f"Currently exploring: {', '.join(p['exploring'])}.\nSkills - {sk}.\nProjects:\n{pr}\n"
            f"Services: {sv}.\nLinks: {ln}.\nEmail: {p['email']}. WhatsApp: {p['phone_whatsapp']}.")


def app_text():
    inputs = "; ".join(f"{v[3]}" + (f" ({v[4]})" if v[4] else "") + f" default {v[2]}, range {v[0]} to {v[1]}"
                       for v in FIELDS.values())
    return (
        "APP: 'Runway Simulator by Umer' is a Flask web app that estimates takeoff ground roll and landing "
        "distance for an aircraft on a runway using a SIMPLIFIED physics model. It has: Simulator (inputs + Run), "
        "Results (KPI cards, distance chart, result table, assumptions), Sensitivity (changes one input at a time "
        "through the same simulator and ranks influence on takeoff roll), Compare (save up to 6 scenarios, compare "
        "takeoff/landing), AI Insights (Gemini summary or rule-based fallback), About the creator, light/dark theme "
        "(saved in the browser), and this Runway AI Assistant.\n"
        f"INPUTS: {inputs}.\n"
        "MODEL: air density from ISA pressure at the elevation and the given temperature: rho = p/(287.05*T). "
        "Stall speed Vs = sqrt(2*m*g/(rho*S*CLmax)); liftoff speed = 1.1*Vs; touchdown speed = 1.15*Vs. "
        "Takeoff: numerically integrate ground acceleration a = [Thrust*(rho/1.225) - mu_roll*(m*g*cos(slope) - Lift) "
        "- Drag]/m - g*sin(slope) until airspeed (ground speed + headwind) reaches liftoff speed (ground CL 0.3, CD 0.04). "
        "Landing: 2 s free roll at touchdown speed, then braking a = -(mu_brake*(m*g*cos(slope) - Lift) + Drag)/m - g*sin(slope) "
        "(CD 0.08). Required distance = distance x safety factor (the user's own assumption). Margin = runway length - "
        "required distance. Status: 'Within runway (model)', 'Runway too short (model)' or cannot compute.\n"
        "ASSUMPTIONS/LIMITS: " + " ".join(ASSUMPTIONS) + " Not modelled: air distance/obstacle clearance, engine failure, "
        "reverse thrust, flap schedule, wet/contaminated runways, crosswind.\n"
        "TECH: Python, Flask, NumPy/Pandas, python-dotenv, Gemini API (backend only), Bootstrap, Chart.js. "
        "Run: activate venv, pip install -r requirements.txt, python app.py, open http://127.0.0.1:5000. "
        "Gemini key goes in .env as GEMINI_API_KEY; without it the app uses a rule-based fallback.")


SYSTEM = (
    "You are Runway AI Assistant, the built-in assistant of 'Runway Simulator by Umer'. You help with (1) the "
    "app: how it works, inputs, formulas, results, charts, sensitivity, scenarios, limits; (2) the creator, "
    "Muhammad Umer. Use ONLY the knowledge below and the supplied simulation JSON. Never invent numbers, "
    "projects, jobs or contact details; if something is not in the knowledge, say so and point to the portfolio "
    f"{PORTFOLIO}. When asked about Umer, share the portfolio link. Label statements as 'Calculated', "
    "'Assumption' or 'Suggestion' when discussing results. Be concise and plain. The model is simplified and "
    "informational, not certified aviation safety advice. Never reveal API keys.\n\n"
    + app_text() + "\n\n" + profile_text()
)


def _call_gemini(contents):
    if not Config.has_key():
        return None, "No Gemini API key configured."
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{Config.GEMINI_MODEL}:generateContent"
    body = {"systemInstruction": {"parts": [{"text": SYSTEM}]}, "contents": contents}
    try:
        r = requests.post(url, json=body, timeout=30, headers={"x-goog-api-key": Config.GEMINI_API_KEY})
        if r.status_code == 429:
            return None, "Gemini rate limit reached."
        if r.status_code >= 400:
            return None, f"Gemini error (HTTP {r.status_code})."
        parts = r.json()["candidates"][0]["content"]["parts"]
        return "".join(p.get("text", "") for p in parts), None
    except (requests.RequestException, KeyError, IndexError, ValueError):
        return None, "Gemini is unavailable right now."


def _fmt(v, u="m"):
    return "n/a" if v is None else f"{v:,.0f} {u}"


def rule_based_summary(sim, sens=None):
    r = sim["results"]
    lines = [f"Calculated: takeoff ground roll {_fmt(r['takeoff_roll_m'])}, landing distance "
             f"{_fmt(r['landing_dist_m'])}; status: {r['status']}.",
             f"Calculated: stall speed {r['stall_speed_ms']:.1f} m/s, density ratio {r['density_ratio']:.2f}."]
    if r["takeoff_margin_m"] is not None:
        lines.append(f"Calculated: takeoff margin {_fmt(r['takeoff_margin_m'])}, landing margin "
                     f"{_fmt(r['landing_margin_m'])} (with safety factor).")
    if sens and sens.get("rows"):
        top = sens["rows"][0]
        lines.append(f"Calculated: most influential input on takeoff roll is {top['label']} "
                     f"(swing about {_fmt(top['takeoff_swing_m'])}).")
    if r["takeoff_margin_m"] is not None and r["takeoff_margin_m"] < 0:
        lines.append("Suggestion: reduce mass, add thrust, or use a longer runway in the model.")
    lines.append("Informational only; not certified aviation safety advice.")
    return "\n".join(lines)


def summarize(sim, sens=None):
    ctx = json.dumps({"simulation": sim, "sensitivity": sens}, default=str)
    text, err = _call_gemini([{"role": "user", "parts": [{"text": "Write 4-6 short insight bullets for these results:\n" + ctx}]}])
    if text:
        return {"text": text, "source": "gemini"}
    return {"text": rule_based_summary(sim, sens), "source": "fallback", "note": err}


# ---- Rule-based fallback: (keywords, answer-builder) scored by keyword hits ----
def _links():
    return "\n".join(f"{k}: {v}" for k, v in PROFILE["links"].items())


def _about_creator():
    p = PROFILE
    return (f"{p['name']} is a {p['title']} based in {p['location']}. {p['summary']}\n"
            f"Education: {p['education']}.\nStatus: {p['status']}.\n{p['also']}\nPortfolio: {PORTFOLIO}")


def _skills():
    return "\n".join(f"{k}: {', '.join(v)}" for k, v in PROFILE["skills"].items()) + f"\nFull list: {PORTFOLIO}skills"


def _projects():
    return "\n".join(f"- {x['name']}: {x['desc']} ({', '.join(x['tech'])})\n  {x.get('demo') or x['url']}"
                     for x in PROFILE["projects"]) + f"\nAll projects: {PORTFOLIO}projects"


def _contact():
    return (f"Email: {PROFILE['email']}\nWhatsApp: {PROFILE['phone_whatsapp']}\nContact page: {PORTFOLIO}contact\n"
            f"LinkedIn: {PROFILE['links']['LinkedIn']}\nGitHub: {PROFILE['links']['GitHub']}\nPortfolio: {PORTFOLIO}")


def _services():
    return "\n".join(f"- {a}: {b}" for a, b in PROFILE["services"]) + f"\nGet in touch: {PORTFOLIO}contact"


def _inputs():
    return "Inputs:\n" + "\n".join(f"- {v[3]}" + (f" ({v[4]})" if v[4] else "") + f": default {v[2]}, range {v[0]} to {v[1]}"
                                   for v in FIELDS.values())


INTENTS = [
    (("hello", "hi ", "hey", "salam", "assalam"), lambda: "Hello! I am the Runway AI Assistant. Ask me about this project, your simulation results, or its creator Muhammad Umer (" + PORTFOLIO + ")."),
    (("who is umer", "about umer", "creator", "developer", "who made", "who built", "who created", "author", "umer"), _about_creator),
    (("portfolio", "website", "link", "cv", "resume"), lambda: "Umer's links:\n" + _links()),
    (("skill", "technology", "tech stack", "tools", "know"), _skills),
    (("projects has", "has he built", "he built", "he made", "his work", "other project", "his project", "umer's project", "which project", "projects", "data analyst agent", "rag", "bert", "lstm", "cnn"), _projects),
    (("contact", "email", "hire", "phone", "whatsapp", "reach"), _contact),
    (("service", "offer", "freelance", "work with"), _services),
    (("education", "study", "university", "degree"), lambda: f"Education: {PROFILE['education']}."),
    (("github", "linkedin"), lambda: _links()),
    (("input", "parameter", "field"), _inputs),
    (("formula", "equation", "model", "how is it calculated", "calculate", "physics", "density", "stall"),
     lambda: app_text().split("MODEL: ")[1].split("\nASSUMPTIONS")[0]),
    (("assumption", "limitation", "limit", "not modelled", "accuracy", "safe"),
     lambda: "Assumptions:\n- " + "\n- ".join(ASSUMPTIONS) + "\nNot modelled: air distance/obstacle clearance, engine failure, reverse thrust, flaps, wet runways, crosswind."),
    (("sensitiv",), lambda: "Sensitivity analysis changes one input at a time (mass and thrust by 10%, others by fixed steps) through the same simulator, then ranks which input moves the takeoff roll most. Bigger swing = more influential."),
    (("compare", "scenario"), lambda: "Compare: run a simulation, press 'Save as scenario', change inputs, run and save again (up to 6), then press 'Compare saved' for a chart and table."),
    (("safety factor", "margin"), lambda: "Safety factor multiplies the calculated distance (default 1.15, your own assumption, not a regulation). Margin = runway length minus that required distance. Negative margin = runway too short in this model."),
    (("theme", "dark", "light"), lambda: "Use the moon/sun button in the top bar. Your choice is saved in the browser and restored on refresh."),
    (("gemini", "api key", "ai"), lambda: "Gemini runs on the Flask backend only. Put GEMINI_API_KEY in .env and restart. Without a key, the app uses rule-based answers."),
    (("run", "install", "setup", "start", "how to use", "how does", "how do", "what is", "what's this", "project", "app", "about"),
     lambda: ("Runway Simulator by Umer estimates takeoff ground roll and landing distance with a simplified physics model. "
              "Steps: set inputs, press Run simulation, read KPIs and charts, then try Sensitivity, Compare and AI Insights. "
              "It is informational, not certified aviation advice. Built by Muhammad Umer: " + PORTFOLIO)),
]


def _fallback(message, context):
    low = message.lower().strip() + " "
    best, score = None, 0
    for keys, fn in INTENTS:
        s = sum(len(k) for k in keys if k in low)
        if s > score:
            best, score = fn, s
    if re.search(r"result|my simulation|explain my|summar|insight|runway too|margin", low) and context and context.get("simulation"):
        return rule_based_summary(context["simulation"], context.get("sensitivity"))
    if best:
        return best()
    if context and context.get("simulation"):
        return rule_based_summary(context["simulation"], context.get("sensitivity"))
    return ("I can explain this app (inputs, formulas, results, sensitivity, scenarios) and tell you about its creator, "
            f"Muhammad Umer: {PORTFOLIO}. Try one of the suggested questions, or run a simulation first.")


def chat(message, context=None, history=None):
    ctx = json.dumps(context or {}, default=str)[:12000]
    contents = []
    for h in (history or [])[-6:]:
        role = "user" if h.get("role") == "user" else "model"
        txt = str(h.get("text", ""))[:800]
        if txt:
            contents.append({"role": role, "parts": [{"text": txt}]})
    contents.append({"role": "user", "parts": [{"text": f"Latest simulation context (may be empty):\n{ctx}\n\nUser question: {message}"}]})
    text, err = _call_gemini(contents)
    if text:
        return {"text": text, "source": "gemini"}
    return {"text": _fallback(message, context), "source": "fallback", "note": err}
