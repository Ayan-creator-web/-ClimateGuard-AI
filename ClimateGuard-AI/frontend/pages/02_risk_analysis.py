"""
Risk Analysis Page — ClimateGuard AI
Deep dive into risk factors and persona-specific alerts.
"""

import streamlit as st
import requests
import plotly.graph_objects as go

st.set_page_config(page_title="Risk Analysis — ClimateGuard AI", page_icon="⚠️", layout="wide")

st.markdown("""
<style>
    [data-testid="stSidebar"] { background-color: #0f172a; }
    h1, h2, h3 { color: #f1f5f9 !important; }
    .persona-box {
        background: #1e293b;
        border-radius: 10px;
        padding: 12px 16px;
        margin: 6px 0;
        font-size: 14px;
        color: #e2e8f0;
    }
</style>
""", unsafe_allow_html=True)

API_BASE = "http://localhost:8000"

st.title("⚠️ Risk Analysis")
st.caption("Detailed risk breakdown and persona-specific alerts.")

with st.sidebar:
    st.markdown("## ⚙️ Settings")
    city = st.text_input("📍 City", value="Delhi")
    simulate_mode = st.toggle("🔧 Demo Mode", value=True)

if city:
    with st.spinner("Loading risk analysis..."):
        try:
            resp = requests.get(
                f"{API_BASE}/api/weather/current",
                params={"city": city, "simulate": simulate_mode},
                timeout=15,
            )
            data = resp.json()
        except Exception as e:
            st.error(f"Error: {e}")
            st.stop()

    risk = data["risk"]
    w    = data["weather"]
    score = risk["score"]
    level = risk["level"]
    color = risk["color"]

    # ── Score display ───────────────────────────────────────────────────────────
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🎯 Risk Score", f"{score}/100")
    c2.metric("📊 Risk Level", level)
    c3.metric("🌡️ Temperature", f"{w['temp']}°C")
    c4.metric("🌫️ AQI", w.get("aqi") or "N/A")

    st.divider()

    # ── Radar chart ─────────────────────────────────────────────────────────────
    st.subheader("🕸️ Weather Risk Radar")

    categories = ["Heat", "Rain", "Wind", "Humidity", "AQI", "UV", "Visibility"]

    # Normalise each parameter to 0–100 scale for radar
    heat_norm    = min(100, max(0, (w["temp"] - 20) / 30 * 100))
    rain_norm    = min(100, w["precipitation_prob"])
    wind_norm    = min(100, w["wind_speed"] / 80 * 100)
    hum_norm     = min(100, w["humidity"])
    aqi_norm     = min(100, (w.get("aqi") or 0) / 300 * 100)
    uv_norm      = min(100, (w.get("uv_index") or 0) / 12 * 100)
    vis_norm     = min(100, max(0, (10 - (w.get("visibility") or 10)) / 10 * 100))

    values = [heat_norm, rain_norm, wind_norm, hum_norm, aqi_norm, uv_norm, vis_norm]

    fig = go.Figure(go.Scatterpolar(
        r=values + [values[0]],
        theta=categories + [categories[0]],
        fill="toself",
        fillcolor=f"rgba(239,68,68,0.2)",
        line=dict(color=color, width=2),
        name="Risk Profile",
    ))
    fig.update_layout(
        polar=dict(
            bgcolor="#1e293b",
            radialaxis=dict(visible=True, range=[0, 100], gridcolor="#334155", color="#94a3b8"),
            angularaxis=dict(gridcolor="#334155", color="#f1f5f9"),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="#f1f5f9",
        showlegend=False,
        height=400,
    )
    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ── Persona alerts ──────────────────────────────────────────────────────────
    st.subheader("👥 Who Should Be Careful Today?")

    persona_icons = {
        "Traveler": "✈️",
        "Farmer": "🌾",
        "Cyclist/Biker": "🚴",
        "Elderly Person": "👴",
        "Asthma Patient": "🫁",
        "Parent/Child": "👨‍👧",
    }

    for persona, alert in risk.get("persona_alerts", {}).items():
        icon = persona_icons.get(persona, "👤")
        is_alert = "⚠️" in alert
        border_color = "#ef4444" if is_alert else "#22c55e"
        st.markdown(
            f'<div class="persona-box" style="border-left: 4px solid {border_color};">'
            f'<b>{icon} {persona}</b><br>{alert}</div>',
            unsafe_allow_html=True,
        )

    st.divider()

    # ── Risk score explanation ──────────────────────────────────────────────────
    st.subheader("📖 How Is The Risk Score Calculated?")
    st.markdown("""
    The ClimateGuard AI Risk Engine analyses **7 weather parameters** and assigns weighted scores:

    | Factor | Threshold | Max Score |
    |--------|-----------|-----------|
    | 🌡️ Extreme Heat | > 40°C | 35 pts |
    | 🌡️ High Heat | > 35°C | 20 pts |
    | 🌧️ Heavy Rain | > 70% probability | 25 pts |
    | 💨 Strong Wind | > 50 km/h | 15 pts |
    | 💧 High Humidity | > 85% | 10 pts |
    | 🌫️ Poor AQI | > 150 | 20 pts |
    | ☀️ High UV | > 8 | 10 pts |
    | 👁️ Low Visibility | < 2 km | 15 pts |

    **Score Levels:**
    - 🟢 0–20 → Safe
    - 🟡 21–40 → Moderate
    - 🟠 41–70 → High
    - 🔴 71–100 → Extreme
    """)
