"""
Weather Service — ClimateGuard AI
Handles all weather data fetching (live API + simulation mode).
"""

import os
import random
import httpx
from dotenv import load_dotenv
from pathlib import Path
from backend.simulation.mock_data import SIMULATED_CITIES
from datetime import datetime, timedelta

# Load .env from project root regardless of where the script is run from
_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(dotenv_path=_ROOT / ".env", override=True)


class WeatherService:
    BASE_URL = "https://api.openweathermap.org/data/2.5"
    AQI_URL  = "https://api.openweathermap.org/data/2.5/air_pollution"

    def __init__(self):
        self.api_key = os.getenv("OPENWEATHER_API_KEY")

    async def get_live(self, city: str) -> dict:
        if not self.api_key:
            raise ValueError("API key not set. Use simulate=true for demo mode.")

        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get(
                f"{self.BASE_URL}/weather",
                params={"q": city, "appid": self.api_key, "units": "metric"}
            )
            resp.raise_for_status()
            w = resp.json()

            lat, lon = w["coord"]["lat"], w["coord"]["lon"]

            aqi_resp = await client.get(
                self.AQI_URL,
                params={"lat": lat, "lon": lon, "appid": self.api_key}
            )
            aqi_data = aqi_resp.json() if aqi_resp.status_code == 200 else None

        return self._normalize_live(w, aqi_data)

    def _normalize_live(self, w: dict, aqi_data) -> dict:
        aqi_index = None
        if aqi_data and aqi_data.get("list"):
            pm25 = aqi_data["list"][0]["components"].get("pm2_5", 0)
            aqi_index = int(pm25 * 4.5)

        return {
            "city": w["name"],
            "country": w["sys"]["country"],
            "temp": round(w["main"]["temp"], 1),
            "feels_like": round(w["main"]["feels_like"], 1),
            "humidity": w["main"]["humidity"],
            "wind_speed": round(w["wind"]["speed"] * 3.6, 1),
            "wind_direction": w["wind"].get("deg", 0),
            "description": w["weather"][0]["description"].title(),
            "icon": w["weather"][0]["icon"],
            "precipitation_prob": w.get("rain", {}).get("1h", 0) * 10,
            "visibility": round(w.get("visibility", 10000) / 1000, 1),
            "pressure": w["main"]["pressure"],
            "sunrise": w["sys"]["sunrise"],
            "sunset": w["sys"]["sunset"],
            "aqi": aqi_index,
            "uv_index": None,
            "lat": w["coord"]["lat"],
            "lon": w["coord"]["lon"],
            "mode": "live",
        }

    def get_simulated(self, city: str) -> dict:
        base = SIMULATED_CITIES.get(city.lower(), SIMULATED_CITIES["default"])
        return {
            **base,
            "city": city.title(),
            "temp": round(base["temp"] + random.uniform(-2, 2), 1),
            "humidity": min(100, base["humidity"] + random.randint(-5, 5)),
            "wind_speed": round(max(0, base["wind_speed"] + random.uniform(-3, 3)), 1),
            "precipitation_prob": min(100, max(0, base["precipitation_prob"] + random.uniform(-10, 10))),
            "mode": "simulation",
        }

    async def get_forecast(self, city: str, days: int, simulate: bool) -> list:
        if simulate:
            return self._simulated_forecast(city, days)

        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get(
                f"{self.BASE_URL}/forecast",
                params={"q": city, "appid": self.api_key, "units": "metric", "cnt": days * 8}
            )
            resp.raise_for_status()
            data = resp.json()

        daily = {}
        for item in data["list"]:
            date = item["dt_txt"].split(" ")[0]
            if date not in daily or "12:00:00" in item["dt_txt"]:
                daily[date] = {
                    "date": date,
                    "temp_max": item["main"]["temp_max"],
                    "temp_min": item["main"]["temp_min"],
                    "description": item["weather"][0]["description"].title(),
                    "icon": item["weather"][0]["icon"],
                    "risk_params": {
                        "temperature": item["main"]["temp"],
                        "humidity": item["main"]["humidity"],
                        "wind_speed": item["wind"]["speed"] * 3.6,
                        "precipitation_prob": item.get("pop", 0) * 100,
                    },
                }
        return list(daily.values())[:days]

    def _simulated_forecast(self, city: str, days: int) -> list:
        base = self.get_simulated(city)
        forecast = []
        for i in range(days):
            date = (datetime.now() + timedelta(days=i)).strftime("%Y-%m-%d")
            forecast.append({
                "date": date,
                "temp_max": round(base["temp"] + random.uniform(0, 4), 1),
                "temp_min": round(base["temp"] - random.uniform(2, 6), 1),
                "description": random.choice(["Partly Cloudy", "Clear Sky", "Light Rain", "Overcast", "Sunny"]),
                "icon": random.choice(["01d", "02d", "10d", "04d"]),
                "risk_params": {
                    "temperature": base["temp"] + random.uniform(-3, 3),
                    "humidity": min(100, max(0, base["humidity"] + random.randint(-10, 10))),
                    "wind_speed": max(0, base["wind_speed"] + random.uniform(-5, 5)),
                    "precipitation_prob": min(100, max(0, base["precipitation_prob"] + random.uniform(-20, 20))),
                },
            })
        return forecast
