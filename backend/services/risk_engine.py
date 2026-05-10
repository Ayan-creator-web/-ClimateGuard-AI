"""
Risk Engine — ClimateGuard AI
The core differentiator. Converts raw weather data into scored risk intelligence.
"""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class WeatherRiskInput:
    temperature: float          # Celsius
    humidity: float             # %
    wind_speed: float           # km/h
    precipitation_prob: float   # 0–100
    aqi: Optional[int] = None
    uv_index: Optional[float] = None
    visibility: Optional[float] = None  # km


@dataclass
class RiskOutput:
    total_score: int
    level: str
    color: str
    breakdown: dict = field(default_factory=dict)
    recommendations: list = field(default_factory=list)
    persona_alerts: dict = field(default_factory=dict)


class WeatherRiskEngine:
    """
    Converts raw weather data into actionable risk intelligence.
    Signature feature of ClimateGuard AI.
    """

    RISK_WEIGHTS = {
        "extreme_heat":   {"threshold": 40,  "score": 35, "label": "Extreme Heat"},
        "high_heat":      {"threshold": 35,  "score": 20, "label": "High Heat"},
        "heavy_rain":     {"threshold": 70,  "score": 25, "label": "Heavy Rain Likely"},
        "strong_wind":    {"threshold": 50,  "score": 15, "label": "Strong Wind"},
        "high_humidity":  {"threshold": 85,  "score": 10, "label": "High Humidity"},
        "poor_aqi":       {"threshold": 150, "score": 20, "label": "Poor Air Quality"},
        "high_uv":        {"threshold": 8,   "score": 10, "label": "High UV Index"},
        "low_visibility": {"threshold": 2,   "score": 15, "label": "Low Visibility"},
    }

    RISK_LEVELS = [
        (0,  20,  "Safe",     "#22c55e"),
        (21, 40,  "Moderate", "#eab308"),
        (41, 70,  "High",     "#f97316"),
        (71, 100, "Extreme",  "#ef4444"),
    ]

    def compute(self, data: WeatherRiskInput) -> RiskOutput:
        score = 0
        breakdown = {}

        # Temperature
        if data.temperature >= self.RISK_WEIGHTS["extreme_heat"]["threshold"]:
            pts = self.RISK_WEIGHTS["extreme_heat"]["score"]
            score += pts
            breakdown["Extreme Heat"] = pts
        elif data.temperature >= self.RISK_WEIGHTS["high_heat"]["threshold"]:
            pts = self.RISK_WEIGHTS["high_heat"]["score"]
            score += pts
            breakdown["High Heat"] = pts

        # Rain
        if data.precipitation_prob >= self.RISK_WEIGHTS["heavy_rain"]["threshold"]:
            pts = self.RISK_WEIGHTS["heavy_rain"]["score"]
            score += pts
            breakdown["Heavy Rain Likely"] = pts

        # Wind
        if data.wind_speed >= self.RISK_WEIGHTS["strong_wind"]["threshold"]:
            pts = self.RISK_WEIGHTS["strong_wind"]["score"]
            score += pts
            breakdown["Strong Wind"] = pts

        # Humidity
        if data.humidity >= self.RISK_WEIGHTS["high_humidity"]["threshold"]:
            pts = self.RISK_WEIGHTS["high_humidity"]["score"]
            score += pts
            breakdown["High Humidity"] = pts

        # AQI
        if data.aqi and data.aqi >= self.RISK_WEIGHTS["poor_aqi"]["threshold"]:
            pts = self.RISK_WEIGHTS["poor_aqi"]["score"]
            score += pts
            breakdown["Poor Air Quality"] = pts

        # UV
        if data.uv_index and data.uv_index >= self.RISK_WEIGHTS["high_uv"]["threshold"]:
            pts = self.RISK_WEIGHTS["high_uv"]["score"]
            score += pts
            breakdown["High UV Index"] = pts

        # Visibility
        if data.visibility and data.visibility <= self.RISK_WEIGHTS["low_visibility"]["threshold"]:
            pts = self.RISK_WEIGHTS["low_visibility"]["score"]
            score += pts
            breakdown["Low Visibility"] = pts

        score = min(score, 100)

        level, color = "Safe", "#22c55e"
        for low, high, lbl, clr in self.RISK_LEVELS:
            if low <= score <= high:
                level, color = lbl, clr
                break

        return RiskOutput(
            total_score=score,
            level=level,
            color=color,
            breakdown=breakdown,
            recommendations=self._generate_recommendations(data, breakdown, score),
            persona_alerts=self._generate_persona_alerts(breakdown),
        )

    def _generate_recommendations(self, data: WeatherRiskInput, breakdown: dict, score: int) -> list:
        tips = []
        if "Heavy Rain Likely" in breakdown:
            tips.append("🌂 Carry an umbrella — rain probability is high today.")
        if "Extreme Heat" in breakdown or "High Heat" in breakdown:
            tips.append("💧 Stay hydrated. Drink water every 30 minutes if outdoors.")
            tips.append("🏠 Avoid outdoor activity between 12 PM – 4 PM.")
        if "Poor Air Quality" in breakdown:
            tips.append("😷 Wear an N95 mask outdoors. Avoid exercise outside.")
        if "Strong Wind" in breakdown:
            tips.append("🚗 Avoid two-wheelers. Drive carefully on open roads.")
        if "High UV Index" in breakdown:
            tips.append("🧴 Apply SPF 50+ sunscreen. Wear UV-blocking sunglasses.")
        if "Low Visibility" in breakdown:
            tips.append("🚦 Drive slowly. Use fog lights if visibility is below 2 km.")
        if "High Humidity" in breakdown:
            tips.append("👕 Wear light, breathable clothing. Avoid heavy meals.")
        if score <= 20:
            tips.append("✅ Great day! Safe for all outdoor activities.")
        return tips

    def _generate_persona_alerts(self, breakdown: dict) -> dict:
        active = set(breakdown.keys())
        persona_risk_map = {
            "Traveler":       {"Heavy Rain Likely", "Strong Wind", "Low Visibility"},
            "Farmer":         {"Heavy Rain Likely", "High Humidity", "Extreme Heat"},
            "Cyclist/Biker":  {"Heavy Rain Likely", "Strong Wind", "High Heat"},
            "Elderly Person": {"Extreme Heat", "Poor Air Quality", "High Humidity"},
            "Asthma Patient": {"Poor Air Quality", "High Humidity"},
            "Parent/Child":   {"Extreme Heat", "High UV Index", "Poor Air Quality"},
        }
        alerts = {}
        for persona, risks in persona_risk_map.items():
            triggered = active & risks
            alerts[persona] = (
                f"⚠️ Alert: {', '.join(triggered)}" if triggered
                else "✅ No significant risk for your profile today."
            )
        return alerts
