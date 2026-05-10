"""
ClimateGuard AI — Premium Dashboard
Run: streamlit run frontend/app.py
"""

import streamlit as st
import requests
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="ClimateGuard AI",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

MASTER_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;1,9..40,300&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #050a14 !important;
    font-family: 'DM Sans', sans-serif !important;
    color: #e2e8f0 !important;
}

[data-testid="stAppViewContainer"] > div:first-child {
    background: #050a14 !important;
}

/* Ambient glow */
[data-testid="stMain"] {
    background: #050a14 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #07101f 0%, #050a14 100%) !important;
    border-right: 1px solid rgba(14,165,233,0.1) !important;
}

/* Hide default streamlit chrome */
#MainMenu, footer, header, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"] {
    display: none !important;
    visibility: hidden !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 3px; }
::-webkit-scrollbar-track { background: #050a14; }
::-webkit-scrollbar-thumb { background: rgba(14,165,233,0.25); border-radius: 4px; }

/* ── Kill ALL white backgrounds globally ── */
div, section, article, aside, main, header, nav, span, p, label {
    color: inherit;
}

/* Block container */
[data-testid="stMainBlockContainer"],
[data-testid="stBlockContainer"],
.block-container,
[data-testid="stVerticalBlock"],
[data-testid="stHorizontalBlock"] {
    background: transparent !important;
}

/* Every possible white popup / dropdown / overlay */
[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="select"],
[data-baseweb="list"],
[role="listbox"],
[role="option"],
ul[role="listbox"],
li[role="option"] {
    background: #0d1829 !important;
    border: 1px solid rgba(14,165,233,0.15) !important;
    color: #e2e8f0 !important;
}
[role="option"]:hover,
li[role="option"]:hover {
    background: rgba(14,165,233,0.1) !important;
    color: #f1f5f9 !important;
}

/* Spinner overlay */
[data-testid="stSpinner"] > div { background: transparent !important; }
.stSpinner { background: transparent !important; }

/* Metric cards */
[data-testid="stMetric"] {
    background: rgba(255,255,255,0.025) !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 16px !important;
    padding: 18px 20px !important;
    transition: all 0.25s ease !important;
}
[data-testid="stMetric"]:hover {
    background: rgba(14,165,233,0.05) !important;
    border-color: rgba(14,165,233,0.2) !important;
    transform: translateY(-1px) !important;
}
[data-testid="stMetricLabel"] > div {
    font-size: 11px !important;
    font-weight: 600 !important;
    color: #64748b !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
}
[data-testid="stMetricValue"] > div {
    font-family: 'Syne', sans-serif !important;
    font-size: 1.45rem !important;
    font-weight: 700 !important;
    color: #f1f5f9 !important;
}
[data-testid="stMetricDelta"] { color: #64748b !important; font-size: 11px !important; }

/* Text input */
[data-testid="stTextInput"] input,
[data-testid="stTextInput"] input:hover {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
    font-family: 'DM Sans', sans-serif !important;
    padding: 10px 14px !important;
    font-size: 14px !important;
    caret-color: #38bdf8 !important;
}
[data-testid="stTextInput"] input:focus {
    border-color: rgba(14,165,233,0.45) !important;
    box-shadow: 0 0 0 3px rgba(14,165,233,0.07) !important;
    outline: none !important;
    background: rgba(14,165,233,0.04) !important;
}
[data-testid="stTextInput"] input::placeholder { color: #1e3a5f !important; }
[data-testid="stTextInput"] label { color: #475569 !important; font-size: 12px !important; }

/* Select box — full dark treatment */
[data-testid="stSelectbox"] > div > div,
[data-testid="stSelectbox"] > div > div:hover {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
    font-size: 13px !important;
}
[data-testid="stSelectbox"] svg { fill: #475569 !important; }
[data-testid="stSelectbox"] span { color: #e2e8f0 !important; }

/* Toggle */
[data-testid="stToggle"] span { font-size: 13px !important; color: #64748b !important; }

/* Checkbox */
[data-testid="stCheckbox"] span { font-size: 13px !important; color: #64748b !important; }
[data-testid="stCheckbox"] label { color: #64748b !important; }

/* Alert boxes — fully dark */
[data-testid="stAlert"] {
    border-radius: 14px !important;
    border-width: 1px !important;
    background: rgba(239,68,68,0.07) !important;
    color: #fca5a5 !important;
}
[data-testid="stAlert"] * { color: #fca5a5 !important; }
[data-testid="stAlert"] a { color: #f87171 !important; }

/* Notification / info boxes */
[data-testid="stNotification"],
.stNotification {
    background: rgba(14,165,233,0.07) !important;
    border: 1px solid rgba(14,165,233,0.2) !important;
    border-radius: 14px !important;
    color: #7dd3fc !important;
}

/* Expander */
[data-testid="stExpander"] {
    background: rgba(255,255,255,0.02) !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 12px !important;
}
[data-testid="stExpander"] summary { color: #94a3b8 !important; }

/* Dataframe / table */
[data-testid="stDataFrame"],
.dvn-scroller, .stDataFrame {
    background: rgba(255,255,255,0.02) !important;
    border-radius: 12px !important;
    border: 1px solid rgba(255,255,255,0.06) !important;
}
[data-testid="stDataFrame"] th {
    background: rgba(255,255,255,0.05) !important;
    color: #64748b !important;
    font-size: 11px !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    border-color: rgba(255,255,255,0.06) !important;
}
[data-testid="stDataFrame"] td {
    background: transparent !important;
    color: #94a3b8 !important;
    border-color: rgba(255,255,255,0.04) !important;
    font-size: 13px !important;
}
[data-testid="stDataFrame"] tr:hover td {
    background: rgba(255,255,255,0.03) !important;
}

/* Download button */
[data-testid="stDownloadButton"] button {
    background: rgba(16,185,129,0.1) !important;
    color: #34d399 !important;
    border: 1px solid rgba(16,185,129,0.25) !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}

/* Caption / small text */
[data-testid="stCaptionContainer"] p,
.stCaption, caption {
    color: #334155 !important;
    font-size: 12px !important;
}

/* Columns gap background */
[data-testid="column"] { background: transparent !important; }

/* Divider */
hr { border-color: rgba(255,255,255,0.05) !important; margin: 0 !important; }

/* Plotly */
.js-plotly-plot .plotly, .js-plotly-plot { background: transparent !important; }
.modebar { display: none !important; }

/* iframes (plotly embeds) */
iframe { background: transparent !important; }

/* ── Custom UI Components ── */

.logo-wrap {
    padding: 28px 22px 20px;
    border-bottom: 1px solid rgba(255,255,255,0.05);
    margin-bottom: 4px;
}
.logo-icon-wrap { font-size: 32px; margin-bottom: 10px; }
.logo-name {
    font-family: 'Syne', sans-serif;
    font-size: 18px;
    font-weight: 800;
    letter-spacing: -0.02em;
    background: linear-gradient(125deg, #38bdf8 0%, #34d399 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
}
.logo-tagline {
    font-size: 10px;
    color: #1e3a5f;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    margin-top: 2px;
    font-weight: 500;
}

.sb-section { padding: 16px 22px 6px; }
.sb-label {
    font-size: 9.5px;
    font-weight: 700;
    color: #1e3a5f;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.page-header { padding: 30px 4px 22px; }
.page-hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.2rem;
    font-weight: 800;
    letter-spacing: -0.035em;
    color: #f1f5f9;
    line-height: 1.05;
}
.page-hero-sub {
    font-size: 13px;
    color: #334155;
    margin-top: 6px;
    font-weight: 300;
    letter-spacing: 0.02em;
}

.badge-live {
    display: inline-flex; align-items: center; gap: 6px;
    padding: 3px 11px; border-radius: 100px;
    font-size: 10px; font-weight: 600; letter-spacing: 0.1em;
    text-transform: uppercase;
    background: rgba(16,185,129,0.09);
    border: 1px solid rgba(16,185,129,0.22);
    color: #34d399;
}
.badge-live .dot {
    width: 5px; height: 5px; border-radius: 50%;
    background: #34d399;
    animation: blink 2s infinite;
}
.badge-sim {
    display: inline-flex; align-items: center; gap: 6px;
    padding: 3px 11px; border-radius: 100px;
    font-size: 10px; font-weight: 600; letter-spacing: 0.1em;
    text-transform: uppercase;
    background: rgba(245,158,11,0.08);
    border: 1px solid rgba(245,158,11,0.18);
    color: #fbbf24;
}
@keyframes blink {
    0%,100% { opacity:1; } 50% { opacity:0.3; }
}

.weather-hero-card {
    background: linear-gradient(130deg, rgba(14,165,233,0.07) 0%, rgba(16,185,129,0.04) 60%, rgba(5,10,20,0) 100%);
    border: 1px solid rgba(14,165,233,0.13);
    border-radius: 22px;
    padding: 30px 32px;
    position: relative;
    overflow: hidden;
    margin-bottom: 20px;
}
.weather-hero-card::before {
    content:'';
    position:absolute; top:-80px; right:-80px;
    width:240px; height:240px;
    background: radial-gradient(circle, rgba(14,165,233,0.1) 0%, transparent 65%);
    pointer-events:none;
}
.weather-hero-card::after {
    content:'';
    position:absolute; bottom:-60px; left:30%;
    width:180px; height:180px;
    background: radial-gradient(circle, rgba(16,185,129,0.06) 0%, transparent 65%);
    pointer-events:none;
}
.hero-city {
    font-family: 'Syne', sans-serif;
    font-size: 1.8rem;
    font-weight: 800;
    color: #f1f5f9;
    letter-spacing: -0.03em;
}
.hero-desc { font-size: 14px; color: #475569; margin-top: 3px; font-weight: 300; }
.hero-temp {
    font-family: 'Syne', sans-serif;
    font-size: 3.8rem;
    font-weight: 800;
    color: #f1f5f9;
    letter-spacing: -0.05em;
    line-height: 1;
}
.hero-feels { font-size: 12px; color: #334155; margin-top: 4px; }

.glass-panel {
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 20px;
    padding: 24px;
    position: relative; overflow: hidden;
}
.glass-panel::before {
    content:'';
    position:absolute; top:0; left:0; right:0; height:1px;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.08), transparent);
}

.sec-title {
    font-family: 'Syne', sans-serif;
    font-size: 10.5px;
    font-weight: 700;
    color: #334155;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    margin-bottom: 16px;
    display: flex; align-items: center; gap: 10px;
}
.sec-title::after {
    content:''; flex:1; height:1px;
    background: linear-gradient(90deg, rgba(255,255,255,0.06), transparent);
}

.tip-row {
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.06);
    border-left: 3px solid #0ea5e9;
    border-radius: 0 12px 12px 0;
    padding: 13px 17px;
    margin: 7px 0;
    font-size: 13.5px;
    color: #94a3b8;
    line-height: 1.55;
    transition: all 0.2s;
}
.tip-row:hover {
    background: rgba(14,165,233,0.05);
    border-left-color: #38bdf8;
    color: #cbd5e1;
}

.p-card {
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 13px;
    padding: 14px 18px;
    margin: 7px 0;
    display: flex; align-items: center; gap: 13px;
    transition: background 0.2s;
}
.p-card:hover { background: rgba(255,255,255,0.04); }
.p-card.danger { border-color: rgba(239,68,68,0.22); background: rgba(239,68,68,0.03); }
.p-card.safe   { border-color: rgba(16,185,129,0.17); background: rgba(16,185,129,0.02); }
.p-icon { font-size: 20px; flex-shrink: 0; }
.p-name { font-size: 10px; font-weight: 700; color: #334155; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 3px; }
.p-text { font-size: 13px; color: #94a3b8; line-height: 1.4; }
.p-badge {
    font-size: 10px; font-weight: 700; letter-spacing: 0.06em;
    padding: 3px 9px; border-radius: 100px; white-space: nowrap;
    flex-shrink: 0;
}

.fc-card {
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px; padding: 18px 14px;
    text-align: center;
    transition: all 0.22s;
}
.fc-card:hover {
    background: rgba(255,255,255,0.045);
    border-color: rgba(14,165,233,0.18);
    transform: translateY(-3px);
}
.fc-day   { font-size: 10px; font-weight: 700; color: #334155; letter-spacing: 0.12em; text-transform: uppercase; }
.fc-date  { font-size: 9.5px; color: #475569; margin: 2px 0 8px; }
.fc-icon  { font-size: 24px; margin: 6px 0; }
.fc-hi    { font-family: 'Syne', sans-serif; font-size: 1.25rem; font-weight: 800; color: #f97316; }
.fc-lo    { font-size: 12px; color: #38bdf8; margin-top: 1px; }
.fc-desc  { font-size: 11px; color: #334155; margin: 5px 0 8px; line-height: 1.3; }
.fc-pill  { display:inline-block; padding:3px 9px; border-radius:100px; font-size:10px; font-weight:700; }

.footer-bar {
    margin-top: 64px;
    padding: 20px 4px;
    border-top: 1px solid rgba(255,255,255,0.04);
    text-align: center;
    font-size: 10px;
    color: #0f172a;
    letter-spacing: 0.12em;
    font-weight: 600;
    text-transform: uppercase;
}
</style>
"""

st.markdown(MASTER_CSS, unsafe_allow_html=True)

API_BASE = "http://localhost:8000"

# ── SIDEBAR ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="logo-wrap">
        <div class="logo-icon-wrap">🌤️</div>
        <div class="logo-name">ClimateGuard AI</div>
        <div class="logo-tagline">Weather Intelligence Platform</div>
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="sb-section"><div class="sb-label">Location</div>', unsafe_allow_html=True)
    city = st.text_input("city_input", value="Mumbai", placeholder="Enter city...", label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="sb-section"><div class="sb-label">Data Source</div>', unsafe_allow_html=True)
    simulate_mode = st.toggle("Demo Mode  (no API key needed)", value=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<hr style="margin: 6px 0 2px;">', unsafe_allow_html=True)

    st.markdown('<div class="sb-section"><div class="sb-label">Your Profile</div>', unsafe_allow_html=True)
    persona = st.selectbox("persona_sel", [
        "— Select profile —",
        "✈️  Traveler", "🌾  Farmer", "🚴  Cyclist / Biker",
        "👴  Elderly Person", "🫁  Asthma Patient", "👨‍👧  Parent / Child"
    ], label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<hr style="margin: 6px 0 2px;">', unsafe_allow_html=True)

    st.markdown('<div class="sb-section"><div class="sb-label">Options</div>', unsafe_allow_html=True)
    save_report = st.checkbox("💾  Save report to disk")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="padding:0 22px; margin-top: 32px;">
        <div style="font-size:9.5px;color:#0f172a;letter-spacing:0.12em;font-weight:600;text-align:center;text-transform:uppercase;">
            v1.0 · Portfolio Project
        </div>
    </div>""", unsafe_allow_html=True)

# ── PAGE HEADER ────────────────────────────────────────────────────────────────
now = datetime.now()
st.markdown(f"""
<div class="page-header">
    <div class="page-hero-title">Weather Intelligence</div>
    <div class="page-hero-sub">{now.strftime('%A, %d %B %Y  ·  %I:%M %p')}</div>
</div>""", unsafe_allow_html=True)

if not city.strip():
    st.markdown('<div style="color:#475569;text-align:center;padding:80px;font-size:15px;">Enter a city in the sidebar.</div>', unsafe_allow_html=True)
    st.stop()

# ── FETCH ──────────────────────────────────────────────────────────────────────
with st.spinner("Analysing weather conditions..."):
    try:
        resp = requests.get(f"{API_BASE}/api/weather/current",
            params={"city":city,"simulate":simulate_mode,"save_report":save_report}, timeout=15)
        resp.raise_for_status()
        data = resp.json()
    except requests.exceptions.ConnectionError:
        st.error("**Backend offline.** Run this in a separate terminal:\n```\nuvicorn backend.main:app --reload --port 8000\n```")
        st.stop()
    except Exception as e:
        st.error(f"Error: {e}")
        st.stop()

w     = data["weather"]
risk  = data["risk"]
score = risk["score"]
level = risk["level"]
color = risk["color"]

badge = ('<span class="badge-sim">⚡ Simulation</span>'
         if w.get("mode") == "simulation"
         else '<span class="badge-live"><span class="dot"></span> Live Data</span>')

# ── HERO CARD ──────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="weather-hero-card">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:16px;">
        <div>
            <div class="hero-city">📍 {data.get('city',city)}, {w.get('country','')}</div>
            <div class="hero-desc">{w.get('description','')}</div>
            <div style="margin-top:14px;">{badge}</div>
        </div>
        <div style="text-align:right;">
            <div class="hero-temp">{w['temp']}°C</div>
            <div class="hero-feels">Feels like {w['feels_like']}°C</div>
        </div>
    </div>
</div>""", unsafe_allow_html=True)

# ── METRICS ────────────────────────────────────────────────────────────────────
c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("💧 Humidity",    f"{w['humidity']}%")
c2.metric("💨 Wind",        f"{w['wind_speed']} km/h")
c3.metric("🌧️ Rain",        f"{w['precipitation_prob']:.0f}%")
c4.metric("🌫️ AQI",         str(w.get("aqi") or "—"))
c5.metric("👁️ Visibility",  f"{w.get('visibility','—')} km")

st.markdown("<br>", unsafe_allow_html=True)

# ── GAUGE + BREAKDOWN ──────────────────────────────────────────────────────────
g_col, b_col = st.columns([1,1], gap="large")

level_hex = {"Safe":"#10b981","Moderate":"#f59e0b","High":"#f97316","Extreme":"#ef4444"}
lc = level_hex.get(level,"#10b981")

with g_col:
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown('<div class="sec-title">Risk Score</div>', unsafe_allow_html=True)
    fig_g = go.Figure(go.Indicator(
        mode="gauge+number", value=score,
        number={"suffix":"/100","font":{"size":44,"color":lc,"family":"Syne"}},
        title={"text":f"<span style='font-size:15px;color:{lc};font-weight:700;'>{level}</span>",
               "font":{"size":15}},
        gauge={
            "axis":{"range":[0,100],"tickcolor":"#1e293b","tickwidth":1,
                    "tickvals":[0,25,50,75,100],"tickfont":{"color":"#334155","size":10}},
            "bar":{"color":lc,"thickness":0.22},
            "bgcolor":"rgba(0,0,0,0)","bordercolor":"rgba(0,0,0,0)",
            "steps":[
                {"range":[0,20],"color":"rgba(16,185,129,0.1)"},
                {"range":[20,40],"color":"rgba(245,158,11,0.09)"},
                {"range":[40,70],"color":"rgba(249,115,22,0.09)"},
                {"range":[70,100],"color":"rgba(239,68,68,0.09)"},
            ],
            "threshold":{"line":{"color":lc,"width":3},"thickness":0.82,"value":score},
        },
    ))
    fig_g.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#475569", height=265,
        margin=dict(t=44,b=12,l=24,r=24),
    )
    st.plotly_chart(fig_g, use_container_width=True, config={"displayModeBar":False})
    st.markdown('</div>', unsafe_allow_html=True)

with b_col:
    st.markdown('<div class="glass-panel" style="height:100%">', unsafe_allow_html=True)
    st.markdown('<div class="sec-title">Risk Breakdown</div>', unsafe_allow_html=True)
    if risk.get("breakdown"):
        df_b = pd.DataFrame(list(risk["breakdown"].items()),columns=["Factor","Score"]).sort_values("Score")
        fig_b = px.bar(df_b,x="Score",y="Factor",orientation="h",
                       color="Score",color_continuous_scale=["#10b981","#f59e0b","#ef4444"],
                       range_color=[0,35],text="Score")
        fig_b.update_traces(textposition="outside",textfont_color="#64748b",
                            marker_line_width=0,textfont_size=11)
        fig_b.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
            font_color="#64748b",font_family="DM Sans",
            xaxis=dict(gridcolor="rgba(255,255,255,0.04)",tickfont_color="#334155",
                       zerolinecolor="rgba(255,255,255,0.05)",range=[0,44]),
            yaxis=dict(gridcolor="rgba(0,0,0,0)",tickfont_color="#94a3b8",tickfont_size=12),
            coloraxis_showscale=False,
            height=248,margin=dict(l=0,r=44,t=8,b=10),
        )
        st.plotly_chart(fig_b, use_container_width=True, config={"displayModeBar":False})
    else:
        st.markdown("""
        <div style="display:flex;flex-direction:column;align-items:center;
                    justify-content:center;height:200px;gap:10px;">
            <div style="font-size:36px;">✅</div>
            <div style="font-size:14px;color:#10b981;font-weight:600;">No risk factors today</div>
            <div style="font-size:12px;color:#334155;">All conditions within safe limits.</div>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── TIPS + PERSONAS ────────────────────────────────────────────────────────────
t_col, p_col = st.columns([1,1], gap="large")

with t_col:
    st.markdown('<div class="sec-title">💡 Smart Recommendations</div>', unsafe_allow_html=True)
    tips = risk.get("recommendations",[])
    if tips:
        for tip in tips:
            st.markdown(f'<div class="tip-row">{tip}</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="tip-row">✅ All clear — great day to be outdoors!</div>', unsafe_allow_html=True)

with p_col:
    st.markdown('<div class="sec-title">👥 Who Should Be Careful</div>', unsafe_allow_html=True)
    icons_map = {"Traveler":"✈️","Farmer":"🌾","Cyclist/Biker":"🚴",
                 "Elderly Person":"👴","Asthma Patient":"🫁","Parent/Child":"👨‍👧"}
    for pname, alert in risk.get("persona_alerts",{}).items():
        is_alert = "⚠️" in alert
        cls  = "danger" if is_alert else "safe"
        icon = icons_map.get(pname,"👤")
        body = alert.replace("⚠️ Alert: ","").replace("✅ No significant risk for your profile today.","Safe — no specific risks today.")
        bc   = "#ef4444" if is_alert else "#10b981"
        bbg  = "rgba(239,68,68,0.1)" if is_alert else "rgba(16,185,129,0.1)"
        btxt = "⚠ Risk" if is_alert else "✓ Safe"
        st.markdown(f"""
        <div class="p-card {cls}">
            <div class="p-icon">{icon}</div>
            <div style="flex:1;min-width:0;">
                <div class="p-name">{pname}</div>
                <div class="p-text">{body}</div>
            </div>
            <div class="p-badge" style="color:{bc};background:{bbg};">{btxt}</div>
        </div>""", unsafe_allow_html=True)

# ── PERSONALISED BANNER ────────────────────────────────────────────────────────
if persona and "—" not in persona:
    clean = persona.split("  ",1)[-1].strip()
    alert_text = ""
    for k,v in risk.get("persona_alerts",{}).items():
        if k.lower() in clean.lower() or clean.lower() in k.lower():
            alert_text = v; break
    if alert_text:
        st.markdown("<br>", unsafe_allow_html=True)
        is_d  = "⚠️" in alert_text
        bg    = "rgba(239,68,68,0.06)"  if is_d else "rgba(16,185,129,0.05)"
        bd    = "rgba(239,68,68,0.2)"   if is_d else "rgba(16,185,129,0.17)"
        col   = "#fca5a5" if is_d else "#6ee7b7"
        head  = f"🚨  Alert for {clean}" if is_d else f"✅  You're safe today, {clean}"
        body  = alert_text.replace("⚠️ Alert: ","").replace("✅ No significant risk for your profile today.","All conditions are within safe limits for your profile.")
        st.markdown(f"""
        <div style="background:{bg};border:1px solid {bd};border-radius:16px;padding:22px 26px;margin-top:4px;">
            <div style="font-family:'Syne',sans-serif;font-size:1.05rem;font-weight:700;
                        color:{col};margin-bottom:6px;">{head}</div>
            <div style="font-size:13.5px;color:#64748b;line-height:1.55;">{body}</div>
        </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── 5-DAY FORECAST ─────────────────────────────────────────────────────────────
st.markdown('<div class="sec-title">📅 5-Day Forecast</div>', unsafe_allow_html=True)

try:
    fc = requests.get(f"{API_BASE}/api/weather/forecast",
         params={"city":city,"days":5,"simulate":simulate_mode},timeout=15).json().get("forecast",[])

    def weather_icon(desc):
        d = desc.lower()
        if any(x in d for x in ["clear","sun"]): return "☀️"
        if any(x in d for x in ["thunder","storm"]): return "⛈️"
        if "rain" in d: return "🌧️"
        if any(x in d for x in ["partly","few"]): return "⛅"
        if "cloud" in d or "overcast" in d: return "☁️"
        return "🌤️"

    risk_pill = {
        "Safe":    ("#10b981","rgba(16,185,129,0.1)","rgba(16,185,129,0.18)"),
        "Moderate":("#f59e0b","rgba(245,158,11,0.1)","rgba(245,158,11,0.18)"),
        "High":    ("#f97316","rgba(249,115,22,0.1)","rgba(249,115,22,0.18)"),
        "Extreme": ("#ef4444","rgba(239,68,68,0.1)","rgba(239,68,68,0.18)"),
    }

    fc_cols = st.columns(len(fc), gap="small")
    for i,(day,col) in enumerate(zip(fc, fc_cols)):
        with col:
            dlabel = "Today" if i==0 else datetime.strptime(day["date"],"%Y-%m-%d").strftime("%a")
            ddate  = datetime.strptime(day["date"],"%Y-%m-%d").strftime("%d %b")
            rl = day.get("risk_level","Safe")
            rc,rbg,rbd = risk_pill.get(rl,risk_pill["Safe"])
            st.markdown(f"""
            <div class="fc-card">
                <div class="fc-day">{dlabel}</div>
                <div class="fc-date">{ddate}</div>
                <div class="fc-icon">{weather_icon(day['description'])}</div>
                <div class="fc-hi">{day['temp_max']:.1f}°</div>
                <div class="fc-lo">{day['temp_min']:.1f}°</div>
                <div class="fc-desc">{day['description']}</div>
                <div class="fc-pill" style="color:{rc};background:{rbg};border:1px solid {rbd};">
                    {day['risk_score']} · {rl}
                </div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    df_fc = pd.DataFrame(fc)
    fig_fc = go.Figure()
    fig_fc.add_trace(go.Scatter(
        x=df_fc["date"],y=df_fc["temp_max"],name="Max °C",
        line=dict(color="#f97316",width=2.5),mode="lines+markers",
        marker=dict(size=8,color="#f97316",line=dict(color="#050a14",width=2.5)),
        fill="tozeroy",fillcolor="rgba(249,115,22,0.04)",
    ))
    fig_fc.add_trace(go.Scatter(
        x=df_fc["date"],y=df_fc["temp_min"],name="Min °C",
        line=dict(color="#38bdf8",width=2.5),mode="lines+markers",
        marker=dict(size=8,color="#38bdf8",line=dict(color="#050a14",width=2.5)),
        fill="tonexty",fillcolor="rgba(56,189,248,0.04)",
    ))
    fig_fc.add_trace(go.Bar(
        x=df_fc["date"],y=df_fc["risk_score"],name="Risk",yaxis="y2",
        marker_color="rgba(239,68,68,0.2)",
        marker_line_color="rgba(239,68,68,0.4)",marker_line_width=1,
    ))
    fig_fc.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
        font_color="#475569",font_family="DM Sans",
        xaxis=dict(gridcolor="rgba(255,255,255,0.04)",tickfont_color="#334155",zerolinecolor="rgba(0,0,0,0)"),
        yaxis=dict(title="Temp °C",gridcolor="rgba(255,255,255,0.04)",tickfont_color="#475569",
                   title_font_color="#334155",zerolinecolor="rgba(255,255,255,0.05)"),
        yaxis2=dict(title="Risk Score",overlaying="y",side="right",range=[0,130],
                    tickfont_color="#475569",title_font_color="#334155"),
        legend=dict(bgcolor="rgba(255,255,255,0.02)",font_color="#475569",
                    bordercolor="rgba(255,255,255,0.06)",borderwidth=1,x=0.01,y=0.99),
        height=290,margin=dict(t=16,b=16,l=8,r=8),hovermode="x unified",
    )
    st.plotly_chart(fig_fc, use_container_width=True, config={"displayModeBar":False})

except Exception as e:
    st.warning(f"Forecast data unavailable: {e}")

if save_report and data.get("report_csv"):
    st.markdown(f"""
    <div style="background:rgba(16,185,129,0.05);border:1px solid rgba(16,185,129,0.17);
                border-radius:12px;padding:14px 20px;margin-top:16px;font-size:13px;color:#34d399;">
        ✅ Report saved → <code style="color:#6ee7b7;font-size:12px;">{data['report_csv']}</code>
    </div>""", unsafe_allow_html=True)

st.markdown("""
<div class="footer-bar">
    ClimateGuard AI &nbsp;·&nbsp; FastAPI + Streamlit &nbsp;·&nbsp; Portfolio Project
</div>""", unsafe_allow_html=True)
