"""
Pydantic Models — ClimateGuard AI
Data validation and serialization for all API responses.
"""

from pydantic import BaseModel
from typing import Optional, List, Dict


class WeatherData(BaseModel):
    city: str
    country: str = "XX"
    temp: float
    feels_like: float
    humidity: float
    wind_speed: float
    precipitation_prob: float
    description: str
    icon: str
    visibility: Optional[float] = None
    pressure: Optional[float] = None
    aqi: Optional[int] = None
    uv_index: Optional[float] = None
    lat: float = 0.0
    lon: float = 0.0
    mode: str = "live"


class RiskData(BaseModel):
    score: int
    level: str
    color: str
    breakdown: Dict[str, int] = {}
    recommendations: List[str] = []
    persona_alerts: Dict[str, str] = {}


class WeatherResponse(BaseModel):
    city: str
    weather: dict
    risk: dict


class ForecastDay(BaseModel):
    date: str
    temp_max: float
    temp_min: float
    description: str
    icon: str
    risk_score: int
    risk_level: str


class ForecastResponse(BaseModel):
    city: str
    forecast: List[dict]


class CompareResponse(BaseModel):
    comparison: List[dict]
