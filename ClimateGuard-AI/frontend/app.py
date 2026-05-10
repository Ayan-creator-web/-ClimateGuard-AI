"""
ClimateGuard AI — Streamlit Dashboard
Main dashboard page.
Run with: streamlit run frontend/app.py
"""

import streamlit as st
import requests
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ClimateGuard AI",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS ────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #0f172a; }
    .recommendation-item {
        background: #1e293b;
        border-left: 4px solid #3b82f6;
        padding: 12px 16px;
        margin: 6px 0;
        border-radius: 0 8px 8px 0;
        font-size: 15px;
        color: #e2e8f0;
    }
    .persona-alert {
        background: #1e293b;
        padding: 10px 16px;
        margin: 4px 0;
        border-radius: 8px;
        font-size: 14px;
    }
    h1, h2, h3 { color: #f1f5f9 !important; }
    .stMetric label { color: #94a3b8 !important; }
    [data-testid="stSidebar"] { background-color: #0f172a; }
</style>
""", unsafe_allow_html=True)

API_BASE = "http://localhost:8000"

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🌤️ ClimateGuard AI")
    st.caption("Hyperlocal Weather Intelligence Platform")
    st.divider()

    city = st.text_input("📍 City", value="Mumbai", placeholder="e.g. Delhi, London, Tokyo")
    simulate_mode = st.toggle("🔧 Demo Mode (no API key)", value=True)

    if simulate_mode:
        st.info("Running on simulation data. Toggle off with your OpenWeatherMap key.")

    st.divider()
    st.subheader("👤 Your Profile")
    persona = st.selectbox("I am a...", [
        "— Select —", "Traveler", "Farmer", "Cyclist/Biker",
        "Elderly Person", "Asthma Patient", "Parent/Child"
    ])

    st.divider()
    save_report = st.checkbox("💾 Save report to file")
    st.caption("Saves CSV + TXT to outputs/reports/")

# ── Main ───────────────────────────────────────────────────────────────────────
st.markdown(f"# 🌤️ ClimateGuard AI")
st.caption(f"Weather intelligence for **{city}** — {datetime.now().strftime('%A, %d %B %Y, %I:%M %p')}")

if not city.strip():
    st.warning("Enter a city name in the sidebar to get started.")
    st.stop()

# ── Fetch data ─────────────────────────────────────────────────────────────────
with st.spinner(f"Analysing weather for {city}..."):
    try:
        resp = requests.get(
            f"{API_BASE}/api/weather/current",
            params={"city": city, "simulate": simulate_mode, "save_report": save_report},
            timeout=15,
        )
        resp.raise_for_status()
        data = resp.json()
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to the backend. Make sure it's running:\n\n`uvicorn backend.main:app --reload --port 8000`")
        st.stop()
    except Exception as e:
        st.error(f"Error: {e}")
        st.stop()

w    = data["weather"]
risk = data["risk"]

# ── Risk gauge + metrics ───────────────────────────────────────────────────────
col_gauge, col_metrics = st.columns([1, 2], gap="large")

with col_gauge:
    score = risk["score"]
    color = risk["color"]
    level = risk["level"]

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={"text": f"<b>{level}</b>", "font": {"size": 20, "color": "#f1f5f9"}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "#64748b"},
            "bar": {"color": color},
            "bgcolor": "rgba(0,0,0,0)",
            "steps": [
                {"range": [0,  20], "color": "#14532d"},
                {"range": [20, 40], "color": "#713f12"},
                {"range": [40, 70], "color": "#7c2d12"},
                {"range": [70,100], "color": "#450a0a"},
            ],
        },
        number={"suffix": "/100", "font": {"size": 40, "color": color}},
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#f1f5f9",
        height=260,
        margin=dict(t=60, b=10, l=20, r=20),
    )
    st.plotly_chart(fig, use_container_width=True)

with col_metrics:
    st.markdown(f"### 📍 {data.get('city', city)}, {w.get('country', '')}")
    st.markdown(f"*{w.get('description', '')}*")
    st.markdown("")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🌡️ Temp",     f"{w['temp']}°C",      f"Feels {w['feels_like']}°C")
    c2.metric("💧 Humidity", f"{w['humidity']}%")
    c3.metric("💨 Wind",     f"{w['wind_speed']} km/h")
    c4.metric("🌧️ Rain Prob",f"{w['precipitation_prob']:.0f}%")

    st.markdown("")
    c5, c6, c7 = st.columns(3)
    if w.get("aqi"):
        aqi = w["aqi"]
        label = (
            "Good" if aqi < 50 else "Moderate" if aqi < 100 else
            "Unhealthy" if aqi < 150 else "Very Unhealthy" if aqi < 200 else "Hazardous"
        )
        c5.metric("🌫️ AQI", f"{aqi}", label)
    if w.get("visibility"):
        c6.metric("👁️ Visibility", f"{w['visibility']} km")
    if w.get("pressure"):
        c7.metric("🔵 Pressure", f"{w['pressure']} hPa")

    if w.get("mode") == "simulation":
        st.caption("📡 Simulation mode — data is representative, not live.")

st.divider()

# ── Risk breakdown bar chart ───────────────────────────────────────────────────
if risk.get("breakdown"):
    st.subheader("⚠️ Risk Factor Breakdown")
    df = pd.DataFrame(
        list(risk["breakdown"].items()),
        columns=["Factor", "Score"]
    ).sort_values("Score")

    fig2 = px.bar(
        df, x="Score", y="Factor", orientation="h",
        color="Score", color_continuous_scale=["#22c55e", "#eab308", "#ef4444"],
        range_color=[0, 35], text="Score",
    )
    fig2.update_traces(textposition="outside")
    fig2.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#f1f5f9",
        xaxis=dict(gridcolor="#1e293b"),
        yaxis=dict(gridcolor="#1e293b"),
        coloraxis_showscale=False,
        height=max(180, len(risk["breakdown"]) * 52),
        margin=dict(l=0, r=40, t=10, b=10),
    )
    st.plotly_chart(fig2, use_container_width=True)
else:
    st.success("✅ No significant risk factors detected today.")

# ── Recommendations ────────────────────────────────────────────────────────────
st.subheader("💡 Smart Recommendations")
for tip in risk.get("recommendations", []):
    st.markdown(f'<div class="recommendation-item">{tip}</div>', unsafe_allow_html=True)

# ── Persona alert ──────────────────────────────────────────────────────────────
if persona and persona != "— Select —":
    st.divider()
    st.subheader(f"🎯 Personalised Alert for: {persona}")
    alert = risk.get("persona_alerts", {}).get(persona, "✅ No alerts for your profile today.")
    if "⚠️" in alert:
        st.warning(alert)
    else:
        st.success(alert)

st.divider()

# ── 5-day forecast ─────────────────────────────────────────────────────────────
st.subheader("📅 5-Day Forecast")
try:
    fc_resp = requests.get(
        f"{API_BASE}/api/weather/forecast",
        params={"city": city, "days": 5, "simulate": simulate_mode},
        timeout=15,
    )
    fc_data = fc_resp.json().get("forecast", [])

    cols = st.columns(len(fc_data))
    for i, (day, col) in enumerate(zip(fc_data, cols)):
        with col:
            score_icon = (
                "🟢" if day["risk_score"] <= 20 else
                "🟡" if day["risk_score"] <= 40 else
                "🟠" if day["risk_score"] <= 70 else "🔴"
            )
            label = "Today" if i == 0 else datetime.strptime(day["date"], "%Y-%m-%d").strftime("%a %d")
            st.markdown(f"**{label}**")
            st.caption(day["description"])
            st.metric("↑ High", f"{day['temp_max']:.1f}°C")
            st.metric("↓ Low",  f"{day['temp_min']:.1f}°C")
            st.markdown(f"{score_icon} **{day['risk_score']}/100**")
            st.caption(day["risk_level"])

    # Forecast trend chart
    st.markdown("")
    df_fc = pd.DataFrame(fc_data)
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(
        x=df_fc["date"], y=df_fc["temp_max"],
        name="Max Temp", line=dict(color="#f97316", width=2),
        mode="lines+markers",
    ))
    fig3.add_trace(go.Scatter(
        x=df_fc["date"], y=df_fc["temp_min"],
        name="Min Temp", line=dict(color="#38bdf8", width=2),
        mode="lines+markers",
        fill="tonexty", fillcolor="rgba(56,189,248,0.1)",
    ))
    fig3.add_trace(go.Bar(
        x=df_fc["date"], y=df_fc["risk_score"],
        name="Risk Score", yaxis="y2",
        marker_color="rgba(239,68,68,0.3)",
    ))
    fig3.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#f1f5f9",
        xaxis=dict(gridcolor="#1e293b"),
        yaxis=dict(title="Temperature °C", gridcolor="#1e293b"),
        yaxis2=dict(title="Risk Score", overlaying="y", side="right", range=[0, 100]),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        height=320,
        margin=dict(t=20, b=20),
    )
    st.plotly_chart(fig3, use_container_width=True)

except Exception as e:
    st.warning(f"Could not load forecast: {e}")

# ── Report saved ───────────────────────────────────────────────────────────────
if save_report and data.get("report_csv"):
    st.divider()
    st.success(f"✅ Report saved!\n- CSV: `{data['report_csv']}`\n- TXT: `{data.get('report_txt', '')}`")
