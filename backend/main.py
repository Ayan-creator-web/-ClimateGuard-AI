"""
ClimateGuard AI — FastAPI Backend
Main application entry point.
Run with: uvicorn backend.main:app --reload --port 8000
"""

from dotenv import load_dotenv
from pathlib import Path
load_dotenv(dotenv_path=Path(__file__).resolve().parents[1] / ".env", override=True)

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from backend.services.weather_service import WeatherService
from backend.services.risk_engine import WeatherRiskEngine, WeatherRiskInput
from backend.services.report_service import ReportService
from backend.utils.cache import SimpleCache
from backend.utils.logger import get_logger

logger = get_logger(__name__)

app = FastAPI(
    title="ClimateGuard AI API",
    description="Hyperlocal Weather Intelligence & Risk Alert Platform",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Services
cache = SimpleCache(ttl_seconds=600)
weather_service = WeatherService()
risk_engine = WeatherRiskEngine()
report_service = ReportService()


# ── Endpoints ──────────────────────────────────────────────────────────────────

@app.get("/")
def root():
    return {
        "app": "ClimateGuard AI",
        "version": "1.0.0",
        "docs": "/docs",
        "status": "running",
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/weather/current")
async def get_current_weather(
    city: str = Query(..., description="City name (e.g. Mumbai, Delhi, London)"),
    simulate: bool = Query(True, description="Use simulation mode (no API key needed)"),
    save_report: bool = Query(False, description="Save a CSV + TXT report to outputs/"),
):
    """
    Fetch current weather + risk analysis for any city.
    Use simulate=true for demo mode without an API key.
    """
    cache_key = f"current_{city.lower()}_{simulate}"
    cached = cache.get(cache_key)
    if cached:
        logger.info(f"Cache HIT: {city}")
        return cached

    try:
        if simulate:
            weather = weather_service.get_simulated(city)
        else:
            weather = await weather_service.get_live(city)

        risk_input = WeatherRiskInput(
            temperature=weather["temp"],
            humidity=weather["humidity"],
            wind_speed=weather["wind_speed"],
            precipitation_prob=weather["precipitation_prob"],
            aqi=weather.get("aqi"),
            uv_index=weather.get("uv_index"),
            visibility=weather.get("visibility"),
        )
        risk = risk_engine.compute(risk_input)

        risk_dict = {
            "score": risk.total_score,
            "level": risk.level,
            "color": risk.color,
            "breakdown": risk.breakdown,
            "recommendations": risk.recommendations,
            "persona_alerts": risk.persona_alerts,
        }

        result = {
            "city": weather.get("city", city),
            "weather": weather,
            "risk": risk_dict,
        }

        if save_report:
            csv_path = report_service.save_csv(city, weather, risk_dict)
            txt_path = report_service.save_summary_txt(city, weather, risk_dict)
            result["report_csv"] = csv_path
            result["report_txt"] = txt_path

        cache.set(cache_key, result)
        logger.info(f"Weather fetched for {city} | Risk: {risk.level} ({risk.total_score})")
        return result

    except Exception as e:
        logger.error(f"Error fetching weather for {city}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/weather/forecast")
async def get_forecast(
    city: str = Query(...),
    days: int = Query(5, ge=1, le=7),
    simulate: bool = Query(True),
):
    """Get multi-day forecast with daily risk scores."""
    cache_key = f"forecast_{city.lower()}_{days}_{simulate}"
    cached = cache.get(cache_key)
    if cached:
        return cached

    try:
        forecast_days = await weather_service.get_forecast(city, days, simulate)
        enriched = []
        for day in forecast_days:
            risk_input = WeatherRiskInput(**day["risk_params"])
            risk = risk_engine.compute(risk_input)
            enriched.append({
                **day,
                "risk_score": risk.total_score,
                "risk_level": risk.level,
                "risk_color": risk.color,
            })

        result = {"city": city.title(), "forecast": enriched}
        cache.set(cache_key, result)
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/weather/compare")
async def compare_cities(
    cities: str = Query(..., description="Comma-separated city names (max 5)"),
    simulate: bool = Query(True),
):
    """Compare weather risk scores across multiple cities."""
    city_list = [c.strip() for c in cities.split(",")][:5]
    results = []

    for city in city_list:
        try:
            if simulate:
                data = weather_service.get_simulated(city)
            else:
                data = await weather_service.get_live(city)

            risk = risk_engine.compute(WeatherRiskInput(
                temperature=data["temp"],
                humidity=data["humidity"],
                wind_speed=data["wind_speed"],
                precipitation_prob=data["precipitation_prob"],
                aqi=data.get("aqi"),
                uv_index=data.get("uv_index"),
                visibility=data.get("visibility"),
            ))
            results.append({
                "city": data.get("city", city.title()),
                "temp": data["temp"],
                "humidity": data["humidity"],
                "wind_speed": data["wind_speed"],
                "aqi": data.get("aqi"),
                "description": data.get("description"),
                "risk_score": risk.total_score,
                "risk_level": risk.level,
                "risk_color": risk.color,
            })
        except Exception as e:
            results.append({"city": city.title(), "error": str(e)})

    results.sort(key=lambda x: x.get("risk_score", 0), reverse=True)
    return {"comparison": results}
