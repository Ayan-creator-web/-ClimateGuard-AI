# GitHub Upload Guide — ClimateGuard AI

## Step 1: Create the Repository

1. Go to https://github.com/new
2. Repository name: `ClimateGuard-AI`
3. Description: `AI-powered climate intelligence platform with real-time forecasting, smart risk alerts, and personalized recommendations.`
4. Set to Public
5. Do NOT initialise with README (we have our own)
6. Click "Create repository"

---

## Step 2: Connect & Push (run in your project folder)

```bash
cd ClimateGuard-AI

git init
git add .
git commit -m "feat: initial project scaffold with risk engine and dashboard"

git branch -M main
git remote add origin https://github.com/YOURUSERNAME/ClimateGuard-AI.git
git push -u origin main
```

---

## Step 3: Day-by-Day Commit Plan

| Day | Work Done | Commit Message |
|-----|-----------|----------------|
| 1 | Project structure + env setup | `feat: project scaffold and environment setup` |
| 2 | Simulation data + weather service | `feat: weather service with live and simulation modes` |
| 3 | Risk engine complete | `feat: risk score engine with 7-factor analysis and persona alerts` |
| 4 | FastAPI backend | `feat: REST API endpoints for current, forecast, and compare` |
| 5 | Streamlit dashboard | `feat: interactive dashboard with risk gauge and charts` |
| 6 | Tests + README + docs | `docs: complete README, interview prep, and unit tests` |

---

## GitHub Tags to Add

Go to your repo → About (⚙️ gear icon) → Topics:

```
python fastapi streamlit weather-api risk-analysis
data-visualization dashboard automation openweathermap
portfolio-project
```

---

## IMPORTANT: What NOT to Upload

- ❌ `.env` file (contains your real API key)
- ❌ `outputs/reports/*.csv` (generated files, not source code)
- ✅ `.env.example` (safe template — always upload this)
- ✅ `.gitignore` (already excludes the above)

---

## Making It Look Professional

1. **Add a screenshot** to the README:
   - Take a screenshot of your running dashboard
   - Save to `screenshots/dashboard.png`
   - Add to README: `![Dashboard](screenshots/dashboard.png)`

2. **Pin the repo** on your GitHub profile

3. **Add GitHub Topics** (tags) as listed above

4. **Write a good profile bio** mentioning this project
