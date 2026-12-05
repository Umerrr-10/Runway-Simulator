Runway Simulator by Umer

A Flask web app that estimates takeoff ground roll and landing distance for an aircraft using a simplified physics model. It includes sensitivity analysis, scenario comparison, Gemini-powered insights, and a built-in chatbot (Runway AI Assistant).

Live demo: https://runway-simulator.onrender.com/ (Hosted on Render's free plan. If the site has been idle, the first load can take about a minute.)

Disclaimer: This is a simplified model for learning and demonstration. It is not certified aviation performance data and must not be used for real flight planning or safety decisions.

Features
Simulator: 12 validated inputs (mass, wing area, CLmax, thrust, runway length, elevation, temperature, wind, slope, friction, safety factor).
Results: KPI cards, distance-vs-runway chart, result table, listed assumptions.
Sensitivity analysis: changes one input at a time through the same simulator and ranks the influence on takeoff roll.
Scenario comparison: save up to 6 scenarios and compare them in a chart and table.
AI insights: Gemini summary of your results, with a rule-based fallback when no API key is set.
Runway AI Assistant: chatbot that explains the app, formulas, results, and its creator.
Light and Dark themes: saved in the browser.
About section: creator profile, skills, projects, and contact links.
How the model works (simplified)
Air density from ISA pressure at the airport elevation and the given temperature: rho = p / (287.05 * T).
Stall speed: Vs = sqrt(2 * m * g / (rho * S * CLmax)). Liftoff speed = 1.1 x Vs. Touchdown speed = 1.15 x Vs.
Takeoff: numerical integration of ground acceleration until airspeed (ground speed + headwind) reaches liftoff speed. Thrust is held constant and scaled by density ratio.
Landing: 2 s free roll at touchdown speed, then braking deceleration (no reverse thrust).
Required distance = distance x safety factor (a user-set assumption, not a regulation). Margin = runway length - required distance.

Not modelled: air distance and obstacle clearance, engine failure, reverse thrust, flap schedule, wet or contaminated runways, crosswind.

Tech stack
Backend: Python, Flask, NumPy, Pandas, python-dotenv, Requests, Gunicorn
AI: Google Gemini API (called from the backend only)
Frontend: HTML, CSS, JavaScript, Bootstrap 5, Bootstrap Icons, Chart.js
Project structure
text
runway-simulator/
├── app.py                 # Flask routes and API endpoints
├── config.py              # Environment configuration
├── requirements.txt
├── .env.example           # Example environment variables
├── core/
│   ├── simulator.py       # Physics model and input validation
│   ├── sensitivity.py     # Sensitivity analysis and scenario comparison
│   └── ai_advisor.py      # Gemini integration, chatbot knowledge, fallback
├── static/
│   ├── css/custom.css     # Styling and light/dark themes
│   └── js/
│       ├── charts.js      # Chart.js visualisations
│       └── main.js        # UI logic, API calls, chatbot
└── templates/index.html   # Main dashboard page
Run locally

Windows (PowerShell):

git clone https://github.com/Umerrr-10/runway-simulator.git
cd runway-simulator
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python app.py

Mac / Linux:

git clone https://github.com/Umerrr-10/runway-simulator.git
cd runway-simulator
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py

Open http://127.0.0.1:5000

Gemini API key (optional)
Create a free key at https://aistudio.google.com.
Put it in .env:
GEMINI_API_KEY=your_real_key
Optional: choose another model with GEMINI_MODEL= (default: gemini-2.5-flash).

Without a key the app still works and uses rule-based answers. Never commit .env; it is listed in .gitignore.

API endpoints
Method	Route	Purpose
GET	/api/defaults	Input fields, ranges, defaults, AI status
POST	/api/simulate	Run one simulation
POST	/api/sensitivity	Sensitivity analysis
POST	/api/compare	Compare scenarios
POST	/api/insights	AI or fallback summary
POST	/api/chat	Chatbot reply
GET	/api/profile	Creator profile data
Deploy on Render (free)
Build command: pip install -r requirements.txt
Start command: gunicorn app:app
Environment variables: GEMINI_API_KEY (optional), PYTHON_VERSION=3.12.3
Push to main and Render redeploys automatically.
Roadmap ideas
Monte Carlo risk analysis (thousands of runs with random variation)
ML model trained on real data, compared against the physics model
Saved simulation history and exportable reports
Author

Muhammad Umer: Data Scientist & AI/ML Engineer, Sialkot, Pakistan

Portfolio: https://muhammed-umer.vercel.app/
GitHub: https://github.com/Umerrr-10
LinkedIn: https://www.linkedin.com/in/muhammad-umer-7761572b2
License

MIT License. See LICENSE.
