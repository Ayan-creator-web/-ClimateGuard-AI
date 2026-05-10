"""
ClimateGuard AI — CLI Entry Point
Run a quick weather + risk check from the terminal.

Usage:
    python main.py                        # interactive prompt
    python main.py --city Mumbai          # direct city
    python main.py --city Delhi --live    # use live API
    python main.py --compare Mumbai,Delhi,Bangalore
"""

import argparse
import asyncio
import json
from backend.services.weather_service import WeatherService
from backend.services.risk_engine import WeatherRiskEngine, WeatherRiskInput
from backend.services.report_service import ReportService

weather_service = WeatherService()
risk_engine     = WeatherRiskEngine()
report_service  = ReportService()

LEVEL_COLORS = {
    "Safe":     "\033[92m",   # green
    "Moderate": "\033[93m",   # yellow
    "High":     "\033[33m",   # orange
    "Extreme":  "\033[91m",   # red
}
RESET = "\033[0m"
BOLD  = "\033[1m"


def print_banner():
    print(f"""
{BOLD}╔══════════════════════════════════════╗
║       🌤️  ClimateGuard AI  🌤️         ║
║  Hyperlocal Weather Intelligence      ║
╚══════════════════════════════════════╝{RESET}
""")


async def analyse_city(city: str, live: bool = False, save: bool = False):
    print(f"\n🔍 Fetching weather for: {BOLD}{city}{RESET}", end=" ")

    try:
        if live:
            weather = await weather_service.get_live(city)
            print(f"[LIVE API]")
        else:
            weather = weather_service.get_simulated(city)
            print(f"[SIMULATION MODE]")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return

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
    clr  = LEVEL_COLORS.get(risk.level, "")

    print(f"""
{'─'*44}
  📍 City        : {weather.get('city', city)}, {weather.get('country', '')}
  🌡️  Temperature : {weather['temp']}°C  (feels like {weather['feels_like']}°C)
  💧 Humidity    : {weather['humidity']}%
  💨 Wind Speed  : {weather['wind_speed']} km/h
  🌧️  Rain Prob   : {weather['precipitation_prob']:.0f}%
  🌫️  AQI         : {weather.get('aqi', 'N/A')}
  👁️  Visibility  : {weather.get('visibility', 'N/A')} km
  📝 Description : {weather.get('description', 'N/A')}
{'─'*44}
  {clr}{BOLD}⚠️  Risk Score  : {risk.total_score}/100  — {risk.level}{RESET}
{'─'*44}""")

    if risk.breakdown:
        print("  Risk Factors:")
        for factor, pts in risk.breakdown.items():
            print(f"    • {factor}: {pts} pts")
        print()

    print("  💡 Recommendations:")
    for tip in risk.recommendations:
        print(f"    {tip}")

    print(f"\n  👥 Persona Alerts:")
    for persona, alert in risk.persona_alerts.items():
        print(f"    {persona}: {alert}")

    print(f"{'─'*44}\n")

    if save:
        risk_dict = {
            "score": risk.total_score, "level": risk.level, "color": risk.color,
            "breakdown": risk.breakdown, "recommendations": risk.recommendations,
            "persona_alerts": risk.persona_alerts,
        }
        csv_path = report_service.save_csv(city, weather, risk_dict)
        txt_path = report_service.save_summary_txt(city, weather, risk_dict)
        print(f"  ✅ Reports saved:\n     CSV: {csv_path}\n     TXT: {txt_path}\n")


async def compare_cities(cities: list[str], live: bool = False):
    print(f"\n🗺️  {BOLD}Comparing {len(cities)} cities...{RESET}\n")
    results = []
    for city in cities:
        try:
            weather = weather_service.get_simulated(city) if not live \
                      else await weather_service.get_live(city)
            risk = risk_engine.compute(WeatherRiskInput(
                temperature=weather["temp"],
                humidity=weather["humidity"],
                wind_speed=weather["wind_speed"],
                precipitation_prob=weather["precipitation_prob"],
                aqi=weather.get("aqi"),
            ))
            results.append({
                "city": weather.get("city", city.title()),
                "temp": weather["temp"],
                "risk_score": risk.total_score,
                "risk_level": risk.level,
            })
        except Exception as e:
            print(f"  ❌ {city}: {e}")

    results.sort(key=lambda x: x["risk_score"], reverse=True)

    print(f"  {'City':<20} {'Temp':>8} {'Risk Score':>12} {'Level':<12}")
    print(f"  {'─'*20} {'─'*8} {'─'*12} {'─'*12}")
    for r in results:
        clr = LEVEL_COLORS.get(r["risk_level"], "")
        print(f"  {r['city']:<20} {r['temp']:>7}°C {r['risk_score']:>11}/100 {clr}{r['risk_level']:<12}{RESET}")
    print()


async def main():
    parser = argparse.ArgumentParser(
        description="ClimateGuard AI — Weather Risk Intelligence CLI"
    )
    parser.add_argument("--city",    type=str, help="City name")
    parser.add_argument("--compare", type=str, help="Comma-separated city names")
    parser.add_argument("--live",    action="store_true", help="Use live API (requires API key)")
    parser.add_argument("--save",    action="store_true", help="Save report to outputs/")
    args = parser.parse_args()

    print_banner()

    if args.compare:
        cities = [c.strip() for c in args.compare.split(",")]
        await compare_cities(cities, live=args.live)
    elif args.city:
        await analyse_city(args.city, live=args.live, save=args.save)
    else:
        # Interactive mode
        print("  No arguments provided. Running interactive mode.\n")
        city = input("  Enter city name: ").strip() or "Mumbai"
        save = input("  Save report? (y/n): ").strip().lower() == "y"
        await analyse_city(city, live=False, save=save)


if __name__ == "__main__":
    asyncio.run(main())
