# 🌤️ ClimateGuard AI
### Hyperlocal Weather Intelligence & Risk Alert Platform

> *"ClimateGuard doesn't show you weather. It tells you what the weather means for your life today."*

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-green?logo=fastapi)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35-red?logo=streamlit)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

---

## 📌 What Is This?

ClimateGuard AI is a **weather intelligence platform** — not just a weather app.

Most weather apps show raw data: temperature, humidity, rain chance. ClimateGuard goes further. It **converts raw weather data into a Risk Score**, generates **persona-specific alerts** (for travelers, farmers, cyclists, elderly people), and gives **actionable daily recommendations**.

---

## 🎯 The Core Differentiator: Risk Score Engine

Instead of showing "Temperature: 42°C", ClimateGuard tells you:

```
⚠️  Risk Score: 80/100 — EXTREME
────────────────────────────────────
Risk Factors:
  • Extreme Heat: 35 pts
  • Poor Air Quality: 20 pts
  • Heavy Rain Likely: 25 pts

💡 Recommendations:
  💧 Stay hydrated. Drink water every 30 minutes if outdoors.
  🏠 Avoid outdoor activity between 12 PM – 4 PM.
  😷 Wear an N95 mask outdoors. Avoid exercise outside.

👥 Persona Alerts:
  Traveler:       ⚠️ Alert: Extreme Heat, Poor Air Quality
  Farmer:         ⚠️ Alert: Extreme Heat, Heavy Rain Likely
  Elderly Person: ⚠️ Alert: Extreme Heat, Poor Air Quality
  Cyclist/Biker:  ✅ No significant risk for your profile today.
```

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🌡️ **Real-Time Weather** | Current conditions via OpenWeatherMap API |
| 🔧 **Simulation Mode** | Full demo without any API key |
| ⚠️ **Risk Score Engine** | 7-factor weighted scoring (0–100) |
| 👥 **Persona Alerts** | Custom alerts for 6 different user types |
| 💡 **Smart Recommendations** | Actionable daily advice |
| 📅 **5-Day Forecast** | Multi-day risk trend chart |
| 🗺️ **City Comparison** | Compare risk across up to 5 cities |
| 📋 **Daily Reports** | Auto-generated CSV + TXT + JSON reports |
| 🖥️ **Interactive Dashboard** | Beautiful Streamlit UI with dark theme |
| 🔌 **REST API** | Full FastAPI backend with Swagger docs |
| 💻 **CLI Tool** | Terminal interface for quick lookups |

---

## 🏗️ Architecture

```
User (Browser / Terminal)
        ↓
Streamlit Dashboard (frontend/)
        ↓
FastAPI REST API (backend/main.py)
        ↓
WeatherService → OpenWeatherMap API / Simulation
        ↓
WeatherRiskEngine → Risk Score + Persona Alerts
        ↓
ReportService → CSV / TXT Reports
        ↓
SimpleCache → In-Memory TTL Cache
```

---

## 📁 Folder Structure

```
ClimateGuard-AI/
│
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── services/
│   │   ├── weather_service.py  # API + simulation
│   │   ├── risk_engine.py      # ⭐ Core risk scoring engine
│   │   └── report_service.py   # CSV/TXT report generation
│   ├── models/
│   │   └── weather.py          # Pydantic data models
│   ├── simulation/
│   │   └── mock_data.py        # 11 city simulation profiles
│   └── utils/
│       ├── cache.py            # In-memory TTL cache
│       └── logger.py           # Structured logging
│
├── frontend/
│   ├── app.py                  # Main dashboard
│   └── pages/
│       ├── 01_compare_cities.py
│       ├── 02_risk_analysis.py
│       └── 03_daily_report.py
│
├── outputs/reports/            # Auto-generated reports
├── data/                       # Additional data files
├── tests/                      # Unit tests
├── main.py                     # CLI entry point
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone & Setup

```bash
git clone https://github.com/yourusername/ClimateGuard-AI
cd ClimateGuard-AI

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Environment (Optional for Demo Mode)

```bash
cp .env.example .env
# Add your OpenWeatherMap key if you have one
# Demo mode works WITHOUT any API key
```

### 3. Run Backend

```bash
uvicorn backend.main:app --reload --port 8000
# API docs available at: http://localhost:8000/docs
```

### 4. Run Dashboard (new terminal)

```bash
streamlit run frontend/app.py
# Opens at: http://localhost:8501
```

### 5. CLI Quick Check

```bash
python main.py --city Mumbai
python main.py --compare "Mumbai,Delhi,Bangalore,London,Tokyo"
python main.py --city Delhi --save
```

---

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/weather/current?city=Mumbai` | Current weather + risk |
| GET | `/api/weather/forecast?city=Mumbai&days=5` | 5-day forecast |
| GET | `/api/weather/compare?cities=Mumbai,Delhi,London` | Compare cities |
| GET | `/docs` | Interactive Swagger UI |
| GET | `/health` | Health check |

All endpoints support `?simulate=true` for demo mode.

---

## 🔑 API Key Setup

1. Go to [openweathermap.org](https://openweathermap.org/api)
2. Sign up for free
3. Copy your API key
4. Add to `.env` file: `OPENWEATHER_API_KEY=your_key_here`
5. Toggle off Demo Mode in the dashboard

> **Note:** The app runs fully in Demo Mode without any API key. Perfect for portfolio demos.

---

## 📊 Risk Score Explained

| Factor | Threshold | Score |
|--------|-----------|-------|
| Extreme Heat | > 40°C | 35 pts |
| High Heat | > 35°C | 20 pts |
| Heavy Rain | > 70% probability | 25 pts |
| Strong Wind | > 50 km/h | 15 pts |
| High Humidity | > 85% | 10 pts |
| Poor AQI | > 150 | 20 pts |
| High UV | > 8 | 10 pts |
| Low Visibility | < 2 km | 15 pts |

**Levels:** 🟢 Safe (0–20) · 🟡 Moderate (21–40) · 🟠 High (41–70) · 🔴 Extreme (71–100)

---

## 🎓 Learning Outcomes

- FastAPI async backend development
- REST API design with Pydantic validation
- Modular Python architecture (separation of concerns)
- External API integration + error handling
- Data visualization with Plotly
- Streamlit multi-page applications
- TTL caching for performance
- Environment variable management
- GitHub-ready project structure

---

## 🛣️ Roadmap

- [ ] PostgreSQL for weather history storage
- [ ] APScheduler for automated morning alerts
- [ ] Email/Telegram notification system
- [ ] Weather timeline replay (past 7 days)
- [ ] Docker deployment
- [ ] Streamlit Cloud deployment

---

## 📄 License

MIT License — free to use, modify, and share.

---

*Built as a portfolio project demonstrating Python, API integration, data science, and product engineering.*
