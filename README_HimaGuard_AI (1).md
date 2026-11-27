# 🏔️ HimaGuard AI

**An explainable, AI-inspired mountain landslide risk monitoring and community early-warning prototype.**

> **Prototype status:** This repository demonstrates a software workflow using **simulated sensor data** and experimental weighted scoring. It is **not a validated landslide prediction system**, does not issue real emergency warnings, and must not be used for life-safety decisions.

**NextHorizon Hackathon 2026 · AI Track 06 · Laniakea AI · Team NH26_152**

Demo region: **Rasuwa / Bhote Koshi, Nepal**

---

## 🌍 Motivation

The 2 August 2014 Jure landslide in Nepal blocked the Sunkoshi River. NASA Earth Observatory reported that a downstream gauge recorded no flow for nine hours following the blockage, and later flooding damaged homes as far as six kilometres downstream.

This event illustrates how a slope failure can affect a river corridor and communities downstream. HimaGuard AI explores a transparent software workflow for bringing simulated slope-related observations into a dashboard and alert-review process.

## 🎯 Project objectives

- Simulate readings for rainfall, soil moisture, ground movement and vibration.
- Calculate an explainable composite risk score.
- Display a LOW, MODERATE, HIGH or CRITICAL demonstration level.
- Provide a contributing-factor explanation.
- Expose the workflow through a REST API.
- Visualize assessments and alert history in an interactive dashboard.
- Explore a responsible path toward data integration, research and supervised testing.

## ⚙️ Current prototype

### Implemented

- Scenario-based synthetic sensor data (LOW / MODERATE / HIGH / CRITICAL)
- Explainable weighted scoring
- Risk level categorization and component scores
- FastAPI endpoints
- Streamlit dashboard
- Demonstration alert generation
- Local JSON alert history

### Not yet implemented / validated

- Real sensor hardware integration
- Real-time satellite data ingestion
- A trained and validated predictive ML model
- Scientifically calibrated thresholds
- Field testing in Nepal
- Operational warning delivery to communities or emergency authorities

## 🧠 How it works

```mermaid
flowchart TD
 A[Simulated sensor readings] --> B[Risk engine]
 B --> C[Normalized component scores]
 C --> D[Weighted composite score]
 D --> E[Risk category and explanation]
 E --> F[Alert manager]
 F --> G[JSON alert history]
 B --> H[FastAPI]
 F --> H
 H --> I[Streamlit dashboard]
```

1. The simulator creates synthetic rainfall, soil-moisture, ground-movement and vibration values.
2. The risk engine normalizes inputs to component scores.
3. A weighted composite score is calculated and mapped to a demonstration risk category.
4. The alert manager creates an alert record and stores it in JSON history.
5. FastAPI exposes the data and assessments.
6. The dashboard displays the results and history.

## 📊 Scoring logic (prototype)

Reference maxima used for normalization:

| Input | Reference maximum |
|---|---:|
| Rainfall | 150 mm/hr |
| Soil moisture | 100% |
| Ground movement | 20 mm/hr |
| Vibration | 1.0 |

Weights:

| Component | Weight |
|---|---:|
| Rainfall | 0.30 |
| Soil moisture | 0.25 |
| Ground movement | 0.30 |
| Vibration | 0.15 |

Composite score:

`Score = 0.30R + 0.25S + 0.30G + 0.15V`

where R, S, G and V are the normalized component scores used by the prototype.

| Prototype score | Demonstration label |
|---|---|
| < 25 | LOW |
| 25 to < 50 | MODERATE |
| 50 to < 75 | HIGH |
| ≥ 75 | CRITICAL |

**These weights, ranges and category thresholds are experimental demonstration assumptions—not calibrated hazard thresholds or probability estimates.**

## 🧪 Example test outputs

Examples recorded during local prototype testing:

| Scenario | Example score | Level |
|---|---:|---|
| LOW | 8.63 | LOW |
| MODERATE | 27.08 | MODERATE |
| HIGH | 51.64 | HIGH |
| CRITICAL | 88.05 | CRITICAL |

These are example outputs from synthetic inputs, **not accuracy, recall, lead-time or field-performance metrics**.

## 🖥️ Tech stack

- Python
- FastAPI
- Streamlit
- Pandas
- NumPy
- Plotly
- Requests

## 📁 Project structure

```text
himaguard-ai/
├── ai_engine/
│   ├── sensor_simulator.py
│   └── risk_engine.py
├── backend/
│   └── main.py
├── frontend/
│   └── dashboard.py
├── alerts/
│   └── alert_manager.py
├── data/
├── utils/
├── assets/
├── requirements.txt
└── .gitignore
```

## 🚀 Run locally (Windows)

### 1. Clone

```cmd
git clone https://github.com/rabiul9137/himaguard-ai.git
cd himaguard-ai
```

### 2. Create and activate a virtual environment

```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```cmd
pip install -r requirements.txt
```

### 4. Start the API

From the project root:

```cmd
uvicorn backend.main:app --reload
```

Health endpoint: http://127.0.0.1:8000/health

Interactive API documentation: http://127.0.0.1:8000/docs

### 5. Start the dashboard

Open a **second CMD window**, move to the project directory, activate the virtual environment, then run:

```cmd
cd himaguard-ai
venv\Scripts\activate
streamlit run frontend\dashboard.py
```

The dashboard uses `API_URL` if configured; otherwise it defaults to `http://127.0.0.1:8000`.

## 🔌 API endpoints

| Endpoint | Description |
|---|---|
| `GET /` | Project status |
| `GET /health` | Basic API health status |
| `GET /sensor?scenario=low` | Generate simulated sensor readings |
| `GET /predict?scenario=high` | Run risk calculation and generate an alert record |
| `GET /alerts` | Retrieve saved alert history |

Supported scenarios: `low`, `moderate`, `high`, `critical`.

## 🗺️ Roadmap

- [ ] Consult local geotechnical and disaster-management experts
- [ ] Investigate suitable real sensor integration
- [ ] Explore satellite and terrain data, with source timestamps and limitations
- [ ] Build a dataset of documented landslide events and non-event periods
- [ ] Train and evaluate models using held-out storms and geographically separated data
- [ ] Compare with a rainfall-only baseline
- [ ] Evaluate missed events, false alerts, warning lead time and data quality
- [ ] Run a supervised community drill with local partners
- [ ] Review security, privacy, reliability, governance and maintenance before any operational use

## ⚠️ Safety and limitations

- All sensor readings in the current demonstration are **synthetic**.
- The scoring method is **experimental and not scientifically validated**.
- No trained predictive ML model is currently operating in this prototype.
- No real emergency alerts are being sent.
- The project has not been field-validated in the proposed region.
- Do not use this prototype for evacuation, emergency response or any life-safety decision.
- Any future real warning system must be developed and evaluated with qualified experts, local authorities and affected communities, and must follow established local emergency procedures.

## 📚 References

- NASA Earth Observatory — [Before and After the Sunkosi Landslide (23 September 2014)](https://science.nasa.gov/earth/earth-observatory/before-and-after-the-sunkosi-landslide-84406/)
- NASA LHASA — [Project repository](https://github.com/nasa/LHASA)
- ESA Earth observation training — [Landslide hazard monitoring materials](https://eo4society.esa.int/wp-content/uploads/2023/11/LTC-2023-EO-landslide-hazard_Malet.pdf)
- NextHorizon 2026 — [Programme](https://nexthorizon2026.theioes.org/next-horizon-2026-program-schedule/)

These sources motivate the problem and possible future research. They do not validate the prototype's scoring method.

## 👥 Team

**Laniakea AI** · NextHorizon Hackathon 2026 · AI Track 06 · Team NH26_152

## 🤝 Contributions

Feedback, research collaboration and suggestions for responsible testing are welcome. Please note that any field pilot or operational deployment requires appropriate local partners, expert review, permission, validation and safeguards.

---

**HimaGuard AI — Monitor • Analyze • Early Warning**
