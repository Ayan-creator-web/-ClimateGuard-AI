"""
Tests — ClimateGuard AI
Unit tests for the Risk Engine (the core feature).
Run with: python -m pytest tests/ -v
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.services.risk_engine import WeatherRiskEngine, WeatherRiskInput


engine = WeatherRiskEngine()


def make_input(**kwargs):
    defaults = dict(
        temperature=25.0,
        humidity=60.0,
        wind_speed=15.0,
        precipitation_prob=20.0,
        aqi=80,
        uv_index=5.0,
        visibility=10.0,
    )
    defaults.update(kwargs)
    return WeatherRiskInput(**defaults)


# ── Safe conditions ─────────────────────────────────────────────────────────────

def test_safe_conditions():
    result = engine.compute(make_input())
    assert result.level == "Safe"
    assert result.total_score <= 20
    assert result.color == "#22c55e"


def test_safe_has_positive_recommendation():
    result = engine.compute(make_input())
    assert any("Great day" in r for r in result.recommendations)


# ── Heat ────────────────────────────────────────────────────────────────────────

def test_extreme_heat_detected():
    result = engine.compute(make_input(temperature=42))
    assert "Extreme Heat" in result.breakdown
    assert result.breakdown["Extreme Heat"] == 35


def test_high_heat_detected():
    result = engine.compute(make_input(temperature=37))
    assert "High Heat" in result.breakdown
    assert result.breakdown["High Heat"] == 20


def test_extreme_heat_not_double_counted():
    """Extreme heat should not also trigger High Heat."""
    result = engine.compute(make_input(temperature=42))
    assert "High Heat" not in result.breakdown


# ── Rain ─────────────────────────────────────────────────────────────────────────

def test_heavy_rain_detected():
    result = engine.compute(make_input(precipitation_prob=75))
    assert "Heavy Rain Likely" in result.breakdown
    assert result.breakdown["Heavy Rain Likely"] == 25


def test_low_rain_not_flagged():
    result = engine.compute(make_input(precipitation_prob=30))
    assert "Heavy Rain Likely" not in result.breakdown


# ── Wind ─────────────────────────────────────────────────────────────────────────

def test_strong_wind_detected():
    result = engine.compute(make_input(wind_speed=60))
    assert "Strong Wind" in result.breakdown


# ── AQI ──────────────────────────────────────────────────────────────────────────

def test_poor_aqi_detected():
    result = engine.compute(make_input(aqi=200))
    assert "Poor Air Quality" in result.breakdown
    assert result.breakdown["Poor Air Quality"] == 20


def test_good_aqi_not_flagged():
    result = engine.compute(make_input(aqi=80))
    assert "Poor Air Quality" not in result.breakdown


# ── Score cap ─────────────────────────────────────────────────────────────────────

def test_score_capped_at_100():
    """All extreme conditions at once should not exceed 100."""
    result = engine.compute(make_input(
        temperature=45, humidity=95, wind_speed=80,
        precipitation_prob=90, aqi=300, uv_index=12, visibility=0.5,
    ))
    assert result.total_score <= 100
    assert result.level == "Extreme"


# ── Risk levels ───────────────────────────────────────────────────────────────────

def test_moderate_level():
    result = engine.compute(make_input(precipitation_prob=75))
    assert result.level in ("Moderate", "High", "Extreme")


def test_extreme_level():
    result = engine.compute(make_input(temperature=45, aqi=300, precipitation_prob=90))
    assert result.level == "Extreme"
    assert result.color == "#ef4444"


# ── Persona alerts ────────────────────────────────────────────────────────────────

def test_persona_alerts_present():
    result = engine.compute(make_input())
    assert "Traveler" in result.persona_alerts
    assert "Farmer" in result.persona_alerts
    assert "Elderly Person" in result.persona_alerts


def test_farmer_alert_on_heat_rain():
    result = engine.compute(make_input(temperature=42, precipitation_prob=80))
    farmer_alert = result.persona_alerts.get("Farmer", "")
    assert "⚠️" in farmer_alert


def test_safe_persona_message():
    result = engine.compute(make_input())
    for alert in result.persona_alerts.values():
        assert "✅" in alert


# ── Recommendations ───────────────────────────────────────────────────────────────

def test_umbrella_recommendation_on_rain():
    result = engine.compute(make_input(precipitation_prob=80))
    assert any("umbrella" in r.lower() for r in result.recommendations)


def test_hydration_on_heat():
    result = engine.compute(make_input(temperature=38))
    assert any("hydrat" in r.lower() for r in result.recommendations)


def test_mask_on_poor_aqi():
    result = engine.compute(make_input(aqi=200))
    assert any("mask" in r.lower() or "N95" in r for r in result.recommendations)


if __name__ == "__main__":
    # Run tests manually without pytest
    import traceback
    tests = [v for k, v in list(globals().items()) if k.startswith("test_")]
    passed = 0
    failed = 0
    for test in tests:
        try:
            test()
            print(f"  ✅ {test.__name__}")
            passed += 1
        except Exception as e:
            print(f"  ❌ {test.__name__}: {e}")
            failed += 1

    print(f"\n{'─'*40}")
    print(f"  Results: {passed} passed, {failed} failed")
