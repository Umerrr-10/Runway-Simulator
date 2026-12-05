# ✈️ Runway Simulator by Umer

**A Python based runway performance simulation and analytics platform powered by physics based calculations, sensitivity analysis, and Google's Gemini AI.**

<p align="center">
  <a href="https://runway%2Dsimulator.onrender.com/">
    <img src="https://img.shields.io/badge/Live%20Demo-Visit%20Application-success?style=for-the-badge&logo=render" alt="Live Demo"/>
  </a>
  <a href="https://github.com/Umerrr%2D10/runway%2Dsimulator">
    <img src="https://img.shields.io/badge/GitHub-Source%20Code-black?style=for-the-badge&logo=github" alt="GitHub"/>
  </a>
  <img src="https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python" alt="Python"/>
  <img src="https://img.shields.io/badge/Flask-Backend-lightgrey?style=for-the-badge&logo=flask" alt="Flask"/>
  <img src="https://img.shields.io/badge/Gemini-AI%20Powered-4285F4?style=for-the-badge&logo=google" alt="Gemini AI"/>
</p>

**Live Demo:** [Runway Simulator by Umer](https://runway%2Dsimulator.onrender.com/)

*Note: The application is hosted on Render's free plan. If it has been inactive, the first page load may take approximately one minute.*

> **Disclaimer:** This application uses a simplified physics model for educational and demonstration purposes. It is not certified aviation performance software and must not be used for real flight planning or aviation safety decisions.

---

## 📌 Project Overview

Runway Simulator by Umer is a web based simulation and analytics application designed to estimate aircraft takeoff ground roll and landing distance using a simplified physics model.

The application allows users to enter different aircraft and runway parameters, perform simulations, analyze calculated results, and understand how changing individual parameters affects runway performance estimates.

It combines traditional mathematical calculations with data visualization and Generative AI to make simulation results easier to understand.

The application also integrates Google's Gemini API through a personal AI chatbot called **Runway AI Assistant**, which helps users understand simulation calculations, interpret results, and explore the application's features.

### 🎯 Main Objectives

1. Estimate aircraft takeoff ground roll using a simplified physics model.
2. Estimate landing distance based on defined braking assumptions.
3. Analyze the influence of different parameters through sensitivity analysis.
4. Compare multiple simulation scenarios.
5. Present simulation results through interactive charts and dashboard widgets.
6. Use Gemini AI to generate understandable summaries and insights.
7. Provide an integrated AI chatbot for application assistance.

---

## ✨ Features

### 🛫 1. Runway Performance Simulator

- Estimate aircraft takeoff ground roll.
- Estimate landing distance.
- Accept multiple aircraft and runway parameters.
- Validate user inputs before calculations.
- Display calculated results through KPI cards and tables.
- Show runway distance comparisons and simulation assumptions.

### 📊 2. Sensitivity Analysis

- Analyze how individual input parameters affect takeoff ground roll.
- Change one parameter at a time.
- Reuse the same simulation engine for calculations.
- Rank parameters according to their influence on estimated takeoff roll.
- Visualize the results through interactive charts.

### 🔄 3. Scenario Comparison

- Save up to six simulation scenarios.
- Compare different input configurations.
- View differences in calculated results.
- Display comparisons using charts and tables.

### 🤖 4. Gemini Powered AI Insights

- Generate AI summaries of simulation results.
- Explain important observations.
- Provide understandable interpretations of calculated values.
- Generate recommendations based on supplied simulation data.
- Include a rule based fallback when Gemini is unavailable.

### 💬 5. Runway AI Assistant

A built in personal AI chatbot designed to help users interact with the application.

Capabilities include:

- Explaining how the simulator works.
- Answering questions about simulation parameters.
- Explaining formulas and assumptions.
- Interpreting simulation results.
- Explaining sensitivity analysis.
- Helping users understand different application features.
- Providing assistance using Gemini AI.

### 🎨 6. Professional Dashboard and UI/UX

- Modern and responsive dashboard.
- Professional KPI cards and widgets.
- Interactive charts using Chart.js.
- Light and Dark themes.
- Theme preference saved in browser storage.
- Responsive desktop and mobile layouts.
- Dedicated About section with creator information and contact links.

---

## ⚙️ How the Simulation Model Works

The application uses a simplified physics based model to estimate aircraft takeoff and landing distances.

### 1. Air Density Calculation

Air density is estimated using the ideal gas relationship:

\[
\rho = \frac{p}{287.05 \times T}
\]

Where:

- \(\rho\) = Air density
- \(p\) = Estimated atmospheric pressure
- \(T\) = Absolute air temperature in Kelvin
- 287.05 = Specific gas constant for dry air

Pressure is estimated using the International Standard Atmosphere relationship at the specified airport elevation.

### 2. Stall Speed Calculation

The estimated stall speed is calculated using:

\[
V_s = \sqrt{\frac{2mg}{\rho S C_{Lmax}}}
\]

Where:

- \(m\) = Aircraft mass
- \(g\) = Gravitational acceleration
- \(\rho\) = Air density
- \(S\) = Wing area
- \(C_{Lmax}\) = Maximum lift coefficient

The model uses:

- Liftoff speed = 1.1 × Stall speed
- Touchdown speed = 1.15 × Stall speed

### 3. Takeoff Ground Roll

The simulator uses numerical integration to estimate the aircraft's ground acceleration and distance during takeoff.

The calculation continues until the estimated airspeed, based on ground speed and headwind, reaches the defined liftoff speed.

Thrust is treated as constant and scaled according to the density ratio.

### 4. Landing Distance

The simplified landing model includes:

1. Two seconds of free rolling at touchdown speed.
2. Braking deceleration after the free roll.
3. No reverse thrust.

The resulting estimated distance is used to calculate the required landing distance.

### 5. Required Distance and Runway Margin

The simulator applies a user selected safety factor:

\[
D_{required} = D_{calculated} \times SF
\]

Runway margin is calculated as:

\[
Margin = Runway\ Length - D_{required}
\]

A positive margin means the runway length exceeds the model's estimated required distance. A negative margin means the estimated required distance exceeds the entered runway length.

The safety factor is a user defined modelling assumption, not an aviation regulation.

### Model Limitations

The current simplified model does not include:

- Air distance and obstacle clearance.
- Engine failure scenarios.
- Reverse thrust.
- Flap deployment schedules.
- Wet or contaminated runway modelling.
- Crosswind effects.

Results are estimates based on the implemented assumptions and should not be interpreted as certified aircraft performance data.

---

## 🛠️ Technologies Used

### Backend
<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white"/>
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
</p>

### AI Integration
<p>
  <img src="https://img.shields.io/badge/Google%20Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white"/>
</p>

### Frontend
<p>
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white"/>
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white"/>
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black"/>
  <img src="https://img.shields.io/badge/Bootstrap-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white"/>
  <img src="https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white"/>
</p>

### Tools and Deployment
<p>
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white"/>
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white"/>
  <img src="https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black"/>
</p>

---

## 🏗️ Project Architecture

The application follows a modular architecture that separates simulation calculations, sensitivity analysis, AI functionality, and frontend interactions.

```text
runway simulator/
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
│
├── core/
│   ├── __init__.py
│   ├── simulator.py
│   ├── sensitivity.py
│   └── ai_advisor.py
│
├── static/
│   ├── css/
│   │   └── custom.css
│   │
│   └── js/
│       ├── charts.js
│       └── main.js
│
└── templates/
    └── index.html
```

### Main Modules

| File | Responsibility |
|---|---|
| `app.py` | Flask application, routes, and API endpoints |
| `config.py` | Environment variables and configuration |
| `simulator.py` | Physics model and input validation |
| `sensitivity.py` | Sensitivity analysis and scenario comparison |
| `ai_advisor.py` | Gemini integration, chatbot knowledge, and fallback |
| `custom.css` | Dashboard styling and themes |
| `charts.js` | Interactive Chart.js visualizations |
| `main.js` | Frontend interactions, API calls, and chatbot |
| `index.html` | Main application dashboard |

---

## 🚀 Installation and Setup

Follow these instructions to run the application locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Umerrr-10/runway-simulator.git
cd runway-simulator
```

### 2. Create a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

**Mac / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a local `.env` file by copying `.env.example`.

**Windows:**

```powershell
copy .env.example .env
```

**Mac / Linux:**

```bash
cp .env.example .env
```

### 5. Start the Application

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

---

## 🔑 Gemini API Configuration

The application supports Google's Gemini API for AI generated insights and chatbot responses.

### Setup

1. Visit [Google AI Studio](https://aistudio.google.com/apikey).
2. Create a Gemini API key.
3. Open your local `.env` file.
4. Add your API key:

```env
GEMINI_API_KEY=your_real_api_key
GEMINI_MODEL=gemini-2.5-flash
```

5. Save the file and restart the application.

**Important:**

- The Gemini API key is optional.
- Without a key, the application uses its built in rule based fallback.
- API requests are handled through the Flask backend.
- Never upload your `.env` file or expose your API key publicly.
- The `.env` file is excluded through `.gitignore`.

---

## 🔌 API Endpoints

The Flask backend provides the following API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/defaults` | Returns input fields, ranges, defaults, and AI status |
| POST | `/api/simulate` | Performs a runway simulation |
| POST | `/api/sensitivity` | Performs sensitivity analysis |
| POST | `/api/compare` | Compares simulation scenarios |
| POST | `/api/insights` | Generates AI or fallback summaries |
| POST | `/api/chat` | Handles chatbot conversations |
| GET | `/api/profile` | Returns creator profile information |

---

## 🌐 Deployment

The application is deployed using Render.

**Live Application:** [Runway Simulator by Umer](https://runway%2Dsimulator.onrender.com/)

### Render Configuration

| Setting | Value |
|---|---|
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |
| Python Version | `3.12.3` |
| Deployment Branch | `main` |

### Environment Variables

Configure the following variables in the Render dashboard:

```env
PYTHON_VERSION=3.12.3
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-2.5-flash
```

The Gemini API key is optional.

Push changes to the `main` branch to trigger an automatic redeployment when automatic deployments are enabled.

---

## 🔮 Future Improvements

Some possible improvements for future development include:

- Monte Carlo simulation with randomized input variations.
- Machine learning models trained on relevant real world data.
- Comparison of machine learning predictions with the physics based model.
- Saved simulation history.
- Exportable simulation reports.
- Additional environmental and aircraft performance factors.

These are potential future improvements, not features currently claimed as implemented.

---

## 👨‍💻 About the Developer

**Muhammad Umer**

Data Scientist | AI & Machine Learning Student | Data Analyst

I am an AI and Machine Learning undergraduate interested in Data Science, Machine Learning, Generative AI, and building practical applications that solve real world problems.

This project reflects my interest in combining mathematical modelling, Python development, data visualization, and AI powered assistance into a single application.

### Connect With Me

<p>
  <a href="https://muhammed-umer.vercel.app/">
    <img src="https://img.shields.io/badge/Portfolio-Visit%20Website-blue?style=for-the-badge&logo=googlechrome"/>
  </a>
  <a href="https://github.com/Umerrr-10">
    <img src="https://img.shields.io/badge/GitHub-Follow-black?style=for-the-badge&logo=github"/>
  </a>
  <a href="https://www.linkedin.com/in/muhammad-umer-7761572b2/">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin"/>
  </a>
</p>

📍 Sialkot, Punjab, Pakistan

---

## 📄 License

This project is distributed under the MIT License.

See the [LICENSE](LICENSE) file for details.

---

<p align="center">
  **Built with Python, Physics, Data Analytics, and Gemini AI.**
  
  ⭐ If you find this project interesting, consider giving the repository a star!
</p>
