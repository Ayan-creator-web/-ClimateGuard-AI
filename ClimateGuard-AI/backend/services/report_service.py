"""
Report Service — ClimateGuard AI
Generates CSV and text reports from weather + risk data.
"""

import csv
import os
from datetime import datetime


class ReportService:
    OUTPUT_DIR = "outputs/reports"

    def __init__(self):
        os.makedirs(self.OUTPUT_DIR, exist_ok=True)

    def save_csv(self, city: str, weather: dict, risk: dict) -> str:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.OUTPUT_DIR}/{city.replace(' ', '_')}_{timestamp}.csv"

        row = {
            "timestamp": datetime.now().isoformat(),
            "city": city,
            "temperature_c": weather.get("temp"),
            "feels_like_c": weather.get("feels_like"),
            "humidity_pct": weather.get("humidity"),
            "wind_speed_kmh": weather.get("wind_speed"),
            "precipitation_prob_pct": weather.get("precipitation_prob"),
            "aqi": weather.get("aqi"),
            "visibility_km": weather.get("visibility"),
            "description": weather.get("description"),
            "risk_score": risk.get("score"),
            "risk_level": risk.get("level"),
            "recommendations": " | ".join(risk.get("recommendations", [])),
            "mode": weather.get("mode"),
        }

        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=row.keys())
            writer.writeheader()
            writer.writerow(row)

        return filename

    def save_summary_txt(self, city: str, weather: dict, risk: dict) -> str:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.OUTPUT_DIR}/{city.replace(' ', '_')}_summary_{timestamp}.txt"

        lines = [
            "=" * 50,
            "  CLIMATEGUARD AI — WEATHER REPORT",
            "=" * 50,
            f"  City       : {city}",
            f"  Date/Time  : {datetime.now().strftime('%d %B %Y, %I:%M %p')}",
            f"  Mode       : {weather.get('mode', 'unknown').upper()}",
            "-" * 50,
            "  CURRENT CONDITIONS",
            "-" * 50,
            f"  Temperature : {weather.get('temp')}°C (Feels like {weather.get('feels_like')}°C)",
            f"  Humidity    : {weather.get('humidity')}%",
            f"  Wind Speed  : {weather.get('wind_speed')} km/h",
            f"  Rain Prob   : {weather.get('precipitation_prob', 0):.0f}%",
            f"  AQI         : {weather.get('aqi', 'N/A')}",
            f"  Visibility  : {weather.get('visibility', 'N/A')} km",
            f"  Description : {weather.get('description')}",
            "-" * 50,
            "  RISK ANALYSIS",
            "-" * 50,
            f"  Risk Score  : {risk.get('score')}/100",
            f"  Risk Level  : {risk.get('level')}",
            "",
            "  Risk Breakdown:",
        ]
        for factor, pts in risk.get("breakdown", {}).items():
            lines.append(f"    • {factor}: {pts} pts")

        lines += [
            "",
            "  Recommendations:",
        ]
        for tip in risk.get("recommendations", []):
            lines.append(f"    {tip}")

        lines += [
            "-" * 50,
            "  PERSONA ALERTS",
            "-" * 50,
        ]
        for persona, alert in risk.get("persona_alerts", {}).items():
            lines.append(f"  {persona}: {alert}")

        lines.append("=" * 50)

        with open(filename, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        return filename
