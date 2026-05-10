# ClimateGuard AI — Interview Preparation

## How to Explain This Project (30-second pitch)

> "I built ClimateGuard AI — a weather intelligence platform that doesn't just show weather data,
> but converts it into a Risk Score and personalised alerts. The backend is a FastAPI service
> with a modular risk engine I designed myself. It scores seven weather factors and generates
> advice per user type — different alerts for a farmer vs an asthma patient vs a traveler.
> The frontend is a Streamlit dashboard with a risk gauge, 5-day forecast, and city comparison.
> It has a simulation mode so it runs without any API key — perfect for demos."

---

## 10 Interview Questions & Answers

### 1. "Explain your project."
*See pitch above. Lead with the problem it solves, then the technical approach.*

---

### 2. "Why did you choose FastAPI over Flask?"
FastAPI is async-native (uses Python's `asyncio`), which means it can handle multiple
API requests concurrently without blocking. It also auto-generates Swagger UI docs
from type hints and uses Pydantic for automatic input validation. Flask requires
additional packages and setup to achieve the same.

---

### 3. "How does your Risk Score Engine work?"
It takes 7 weather parameters (temperature, humidity, wind speed, rain probability,
AQI, UV index, visibility) and checks each against thresholds. If a threshold is
crossed, a weighted score is added. Scores are capped at 100 and mapped to four
levels: Safe, Moderate, High, Extreme. The breakdown dictionary shows exactly which
factors contributed.

---

### 4. "What is Pydantic used for?"
Runtime data validation and serialisation. When the API returns data, Pydantic
models enforce that fields are the correct types. If a field is missing or wrong,
it raises a clear error immediately rather than causing a silent bug later.

---

### 5. "How did you handle API failures?"
Every external call is wrapped in a try/except block. If the live API fails, the
error message is structured and returned with an appropriate HTTP status code.
The simulation mode means the app always works for demos even when the API is
unavailable or the rate limit is hit.

---

### 6. "Why Streamlit instead of React/Next.js?"
This is a Python course project targeting Python and data roles. Streamlit is
Python-native, deploys in one command, and is widely used in data science teams
for internal dashboards. Using React would add JavaScript complexity without
adding value for the target audience.

---

### 7. "What is your caching strategy?"
An in-memory TTL (time-to-live) cache stores API responses for 10 minutes.
Same city, same mode = single API call. This reduces latency for repeated requests
and stays within the free tier rate limits of OpenWeatherMap.

---

### 8. "How does simulation mode work?"
A dictionary of 11 realistic city weather profiles with slight random variation
applied on each call (±2°C, ±5% humidity). This makes it feel live without
actually calling an API. It's useful for demos, testing, and running the project
without internet access.

---

### 9. "What would you add next?"
- PostgreSQL to store historical weather data per city
- APScheduler to send automated morning alerts via email
- Docker + deployment to Railway or Render
- A proper user profile system to save persona preferences

---

### 10. "What did you learn from this project?"
- Separation of concerns: keeping the risk engine completely separate from
  data fetching means I can swap APIs without touching logic
- The difference between showing data and providing intelligence
- Async Python with httpx for non-blocking HTTP calls
- How to structure a Python project that's maintainable, not just runnable

---

## HR Explanation (non-technical)

> "I built a smart weather app that tells people what the weather means for their life —
> not just temperature numbers, but actual advice: should you carry an umbrella?
> Is it safe for your grandmother to go outside? Should a farmer irrigate today?
> The app gives a Risk Score out of 100 and custom warnings based on who you are."

---

## GitHub Talking Points

- "It has a full REST API backend, an interactive dashboard, a CLI tool, and unit tests."
- "It runs in demo mode without any API key — easy for anyone to try."
- "The folder structure is modular — each concern has its own file."
- "I wrote 20+ unit tests for the core risk engine."
- "The README has architecture diagrams, setup instructions, and API documentation."
