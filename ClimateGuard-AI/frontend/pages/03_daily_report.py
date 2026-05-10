"""
Daily Report Page — ClimateGuard AI
Generate and download weather reports for any city.
"""

import streamlit as st
import requests
import pandas as pd
from datetime import datetime
import json

st.set_page_config(page_title="Daily Report — ClimateGuard AI", page_icon="📋", layout="wide")

st.markdown("""
<style>
    [data-testid="stSidebar"] { background-color: #0f172a; }
    h1, h2, h3 { color: #f1f5f9 !important; }
</style>
""", unsafe_allow_html=True)

API_BASE = "http://localhost:8000"

st.title("📋 Daily Report")
st.caption("Generate a complete weather + risk report for any city.")

with st.sidebar:
    city = st.text_input("📍 City", value="Kolkata")
    simulate_mode = st.toggle("🔧 Demo Mode", value=True)
    generate_btn = st.button("📊 Generate Report", type="primary", use_container_width=True)

if generate_btn:
    with st.spinner("Generating report..."):
        try:
            resp = requests.get(
                f"{API_BASE}/api/weather/current",
                params={"city": city, "simulate": simulate_mode, "save_report": True},
                timeout=15,
            )
            data = resp.json()
            fc_resp = requests.get(
                f"{API_BASE}/api/weather/forecast",
                params={"city": city, "days": 5, "simulate": simulate_mode},
                timeout=15,
            )
            fc_data = fc_resp.json().get("forecast", [])
        except Exception as e:
            st.error(f"Error: {e}")
            st.stop()

    w    = data["weather"]
    risk = data["risk"]

    # ── Report header ───────────────────────────────────────────────────────────
    st.markdown(f"""
    ## 🌤️ ClimateGuard AI — Daily Report
    **City:** {data.get('city', city)} &nbsp;|&nbsp;
    **Date:** {datetime.now().strftime('%d %B %Y, %I:%M %p')} &nbsp;|&nbsp;
    **Mode:** {'Simulation' if w.get('mode') == 'simulation' else 'Live'}
    """)

    st.divider()

    # ── Current conditions ──────────────────────────────────────────────────────
    st.subheader("🌡️ Current Conditions")
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Temperature",  f"{w['temp']}°C")
    c2.metric("Feels Like",   f"{w['feels_like']}°C")
    c3.metric("Humidity",     f"{w['humidity']}%")
    c4.metric("Wind Speed",   f"{w['wind_speed']} km/h")
    c5.metric("Rain Prob.",   f"{w['precipitation_prob']:.0f}%")

    c6, c7, c8 = st.columns(3)
    c6.metric("AQI",          w.get("aqi") or "N/A")
    c7.metric("Visibility",   f"{w.get('visibility', 'N/A')} km")
    c8.metric("Pressure",     f"{w.get('pressure', 'N/A')} hPa")
    st.caption(f"*{w.get('description', '')}*")

    st.divider()

    # ── Risk summary ────────────────────────────────────────────────────────────
    st.subheader("⚠️ Risk Summary")
    level_colors = {"Safe": "✅", "Moderate": "⚠️", "High": "🚨", "Extreme": "🆘"}
    emoji = level_colors.get(risk["level"], "⚠️")

    st.markdown(f"### {emoji} Risk Score: **{risk['score']}/100** — {risk['level']}")

    if risk.get("breakdown"):
        for factor, pts in risk["breakdown"].items():
            st.markdown(f"- **{factor}**: {pts} points")
    else:
        st.success("No significant risk factors today.")

    st.divider()

    # ── Recommendations ─────────────────────────────────────────────────────────
    st.subheader("💡 Recommendations")
    for tip in risk.get("recommendations", []):
        st.markdown(f"- {tip}")

    st.divider()

    # ── 5-day forecast table ────────────────────────────────────────────────────
    st.subheader("📅 5-Day Forecast")
    if fc_data:
        df = pd.DataFrame([{
            "Date":        d["date"],
            "Description": d["description"],
            "Max Temp °C": d["temp_max"],
            "Min Temp °C": d["temp_min"],
            "Risk Score":  d["risk_score"],
            "Risk Level":  d["risk_level"],
        } for d in fc_data])
        st.dataframe(df, use_container_width=True, hide_index=True)

    st.divider()

    # ── Download JSON ───────────────────────────────────────────────────────────
    st.subheader("⬇️ Download Report")
    report_json = json.dumps({
        "generated_at": datetime.now().isoformat(),
        "city": data.get("city", city),
        "weather": w,
        "risk": risk,
        "forecast": fc_data,
    }, indent=2)

    st.download_button(
        label="📥 Download Report as JSON",
        data=report_json,
        file_name=f"climateguard_{city.lower()}_{datetime.now().strftime('%Y%m%d')}.json",
        mime="application/json",
        use_container_width=True,
    )

    if data.get("report_csv"):
        st.success(f"✅ Report also saved to `{data['report_csv']}`")
else:
    st.info("👈 Select a city and click **Generate Report** to get started.")
