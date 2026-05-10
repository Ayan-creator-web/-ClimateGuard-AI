"""
Compare Cities Page — ClimateGuard AI
Compare weather risk across up to 5 cities side by side.
"""

import streamlit as st
import requests
import plotly.express as px
import pandas as pd

st.set_page_config(page_title="Compare Cities — ClimateGuard AI", page_icon="🗺️", layout="wide")

st.markdown("""
<style>
    [data-testid="stSidebar"] { background-color: #0f172a; }
    h1, h2, h3 { color: #f1f5f9 !important; }
</style>
""", unsafe_allow_html=True)

API_BASE = "http://localhost:8000"

st.title("🗺️ Compare Cities")
st.caption("Compare weather risk scores across multiple cities at a glance.")

with st.sidebar:
    st.markdown("## ⚙️ Settings")
    simulate_mode = st.toggle("🔧 Demo Mode", value=True)

col1, col2 = st.columns([3, 1])
with col1:
    cities_input = st.text_input(
        "Enter cities (comma-separated, max 5)",
        value="Mumbai, Delhi, Bangalore, Kolkata, Chennai",
        placeholder="e.g. Mumbai, London, Tokyo, Dubai",
    )
with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    compare_btn = st.button("🔍 Compare", use_container_width=True, type="primary")

if compare_btn and cities_input:
    with st.spinner("Fetching data for all cities..."):
        try:
            resp = requests.get(
                f"{API_BASE}/api/weather/compare",
                params={"cities": cities_input, "simulate": simulate_mode},
                timeout=20,
            )
            data = resp.json().get("comparison", [])
        except Exception as e:
            st.error(f"Error: {e}")
            st.stop()

    if not data:
        st.warning("No data returned.")
        st.stop()

    valid = [d for d in data if "error" not in d]
    if not valid:
        st.error("All cities failed to fetch.")
        st.stop()

    st.divider()

    # ── Risk score table ────────────────────────────────────────────────────────
    st.subheader("📊 Risk Score Comparison")

    df = pd.DataFrame(valid)

    fig = px.bar(
        df, x="city", y="risk_score",
        color="risk_score",
        color_continuous_scale=["#22c55e", "#eab308", "#ef4444"],
        range_color=[0, 100],
        text="risk_score",
        labels={"risk_score": "Risk Score", "city": "City"},
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#f1f5f9",
        xaxis=dict(gridcolor="#1e293b"),
        yaxis=dict(gridcolor="#1e293b", range=[0, 115]),
        coloraxis_showscale=False,
        height=380,
        margin=dict(t=20, b=20),
    )
    st.plotly_chart(fig, use_container_width=True)

    # ── Temperature comparison ──────────────────────────────────────────────────
    st.subheader("🌡️ Temperature & Humidity")
    c1, c2 = st.columns(2)

    with c1:
        fig2 = px.bar(
            df, x="city", y="temp", color="temp",
            color_continuous_scale=["#38bdf8", "#f97316", "#ef4444"],
            text="temp", labels={"temp": "Temperature °C"},
        )
        fig2.update_traces(texttemplate="%{text}°C", textposition="outside")
        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#f1f5f9", coloraxis_showscale=False, height=300,
            margin=dict(t=10, b=10),
        )
        st.plotly_chart(fig2, use_container_width=True)

    with c2:
        fig3 = px.bar(
            df, x="city", y="humidity", color="humidity",
            color_continuous_scale=["#38bdf8", "#1d4ed8"],
            text="humidity", labels={"humidity": "Humidity %"},
        )
        fig3.update_traces(texttemplate="%{text}%", textposition="outside")
        fig3.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#f1f5f9", coloraxis_showscale=False, height=300,
            margin=dict(t=10, b=10),
        )
        st.plotly_chart(fig3, use_container_width=True)

    # ── City cards ──────────────────────────────────────────────────────────────
    st.subheader("🏙️ City Summary Cards")
    cols = st.columns(len(valid))
    level_emoji = {"Safe": "🟢", "Moderate": "🟡", "High": "🟠", "Extreme": "🔴"}

    for city_data, col in zip(valid, cols):
        with col:
            emoji = level_emoji.get(city_data.get("risk_level", "Safe"), "🟢")
            st.markdown(f"### {emoji} {city_data['city']}")
            st.metric("Risk", f"{city_data['risk_score']}/100", city_data.get("risk_level"))
            st.metric("Temp", f"{city_data['temp']}°C")
            st.metric("Humidity", f"{city_data['humidity']}%")
            if city_data.get("aqi"):
                st.metric("AQI", city_data["aqi"])
            st.caption(city_data.get("description", ""))

    # ── Errors ──────────────────────────────────────────────────────────────────
    errors = [d for d in data if "error" in d]
    if errors:
        st.warning(f"Could not fetch: {', '.join(d['city'] for d in errors)}")
