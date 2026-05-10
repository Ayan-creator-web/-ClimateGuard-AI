"""
ClimateGuard AI — Compare Cities (Premium UI)
"""
import streamlit as st
import requests
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

st.set_page_config(page_title="Compare · ClimateGuard AI", page_icon="🗺️", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');
html,body,[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:#050a14!important;font-family:'DM Sans',sans-serif!important;color:#e2e8f0!important;}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#07101f,#050a14)!important;border-right:1px solid rgba(14,165,233,0.1)!important;}
#MainMenu,footer,header,[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important;}
::-webkit-scrollbar{width:3px;}::-webkit-scrollbar-thumb{background:rgba(14,165,233,0.25);border-radius:4px;}
[data-testid="stTextInput"] input{background:rgba(255,255,255,0.03)!important;border:1px solid rgba(255,255,255,0.09)!important;border-radius:10px!important;color:#e2e8f0!important;font-family:'DM Sans',sans-serif!important;padding:10px 14px!important;}
[data-testid="stTextInput"] input:focus{border-color:rgba(14,165,233,0.45)!important;box-shadow:0 0 0 3px rgba(14,165,233,0.07)!important;}
[data-testid="stToggle"] span{font-size:13px!important;color:#64748b!important;}
hr{border-color:rgba(255,255,255,0.05)!important;margin:0!important;}
.js-plotly-plot,.js-plotly-plot .plotly{background:transparent!important;}
[data-testid="stButton"] button{background:linear-gradient(135deg,#0ea5e9,#0284c7)!important;color:white!important;border:none!important;border-radius:10px!important;font-family:'Syne',sans-serif!important;font-weight:700!important;letter-spacing:0.04em!important;padding:10px 20px!important;transition:all 0.2s!important;}
[data-testid="stButton"] button:hover{transform:translateY(-1px)!important;box-shadow:0 8px 24px rgba(14,165,233,0.3)!important;}
.logo-wrap{padding:28px 22px 20px;border-bottom:1px solid rgba(255,255,255,0.05);margin-bottom:4px;}
.logo-name{font-family:'Syne',sans-serif;font-size:18px;font-weight:800;letter-spacing:-0.02em;background:linear-gradient(125deg,#38bdf8,#34d399);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.logo-tagline{font-size:10px;color:#1e3a5f;letter-spacing:0.14em;text-transform:uppercase;margin-top:2px;}
.sb-section{padding:16px 22px 6px;}
.sb-label{font-size:9.5px;font-weight:700;color:#1e3a5f;letter-spacing:0.16em;text-transform:uppercase;margin-bottom:10px;}
.page-header{padding:30px 4px 22px;}
.page-hero-title{font-family:'Syne',sans-serif;font-size:2.2rem;font-weight:800;letter-spacing:-0.035em;color:#f1f5f9;line-height:1.05;}
.page-hero-sub{font-size:13px;color:#64748b;margin-top:6px;font-weight:300;}
.sec-title{font-family:'Syne',sans-serif;font-size:10.5px;font-weight:700;color:#475569;letter-spacing:0.16em;text-transform:uppercase;margin-bottom:16px;display:flex;align-items:center;gap:10px;}
.sec-title::after{content:'';flex:1;height:1px;background:linear-gradient(90deg,rgba(255,255,255,0.06),transparent);}
.city-card{background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.06);border-radius:18px;padding:22px 18px;text-align:center;transition:all 0.22s;position:relative;overflow:hidden;}
.city-card:hover{background:rgba(255,255,255,0.04);border-color:rgba(14,165,233,0.18);transform:translateY(-3px);}
.city-card::before{content:'';position:absolute;top:0;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,rgba(255,255,255,0.08),transparent);}
.city-name{font-family:'Syne',sans-serif;font-size:1.1rem;font-weight:800;color:#f1f5f9;letter-spacing:-0.02em;}
.city-temp{font-family:'Syne',sans-serif;font-size:2.2rem;font-weight:800;line-height:1.1;margin:10px 0 4px;}
.city-meta{font-size:12px;color:#64748b;margin:3px 0;}
.risk-badge{display:inline-block;padding:4px 12px;border-radius:100px;font-size:11px;font-weight:700;margin-top:12px;letter-spacing:0.05em;}
.glass-panel{background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.06);border-radius:20px;padding:24px;position:relative;overflow:hidden;}
.glass-panel::before{content:'';position:absolute;top:0;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,rgba(255,255,255,0.08),transparent);}
.footer-bar{margin-top:64px;padding:20px 4px;border-top:1px solid rgba(255,255,255,0.04);text-align:center;font-size:10px;color:#0f172a;letter-spacing:0.12em;font-weight:600;text-transform:uppercase;}

/* ── Kill ALL white backgrounds ── */
[data-baseweb="popover"],[data-baseweb="menu"],[data-baseweb="select"],
[data-baseweb="list"],[role="listbox"],[role="option"],
ul[role="listbox"],li[role="option"] {
    background: #0d1829 !important;
    border: 1px solid rgba(14,165,233,0.15) !important;
    color: #e2e8f0 !important;
}
[role="option"]:hover,li[role="option"]:hover {
    background: rgba(14,165,233,0.1) !important; color: #f1f5f9 !important;
}
[data-testid="stMainBlockContainer"],[data-testid="stBlockContainer"],
.block-container,[data-testid="stVerticalBlock"],[data-testid="stHorizontalBlock"],
[data-testid="column"] { background: transparent !important; }
[data-testid="stTextInput"] input::placeholder { color: #1e3a5f !important; }
[data-testid="stTextInput"] label { color: #475569 !important; font-size: 12px !important; }
[data-testid="stSelectbox"] svg { fill: #475569 !important; }
[data-testid="stSelectbox"] span { color: #e2e8f0 !important; }
[data-testid="stAlert"] { background: rgba(239,68,68,0.07) !important; color: #fca5a5 !important; border-radius:14px!important; }
[data-testid="stAlert"] * { color: #fca5a5 !important; }
[data-testid="stDataFrame"] th { background: rgba(255,255,255,0.05) !important; color: #64748b !important; font-size:11px!important; text-transform:uppercase!important; border-color: rgba(255,255,255,0.06) !important; }
[data-testid="stDataFrame"] td { background: transparent !important; color: #94a3b8 !important; border-color: rgba(255,255,255,0.04) !important; }
[data-testid="stCaptionContainer"] p,.stCaption { color: #334155 !important; font-size: 12px !important; }
[data-testid="stCheckbox"] label { color: #64748b !important; }
[data-testid="stDownloadButton"] button { background: rgba(16,185,129,0.1) !important; color: #34d399 !important; border: 1px solid rgba(16,185,129,0.25) !important; border-radius:10px!important; font-weight:600!important; }
[data-testid="stButton"] button { background: linear-gradient(135deg,#0ea5e9,#0284c7) !important; color: white !important; border: none !important; border-radius: 10px !important; font-weight: 700 !important; transition: all 0.2s !important; }
[data-testid="stButton"] button:hover { transform: translateY(-1px) !important; box-shadow: 0 8px 24px rgba(14,165,233,0.3) !important; }
.modebar { display: none !important; }
.js-plotly-plot .plotly,.js-plotly-plot { background: transparent !important; }

</style>
""", unsafe_allow_html=True)

API_BASE = "http://localhost:8000"

with st.sidebar:
    st.markdown("""
    <div class="logo-wrap">
        <div style="font-size:30px;margin-bottom:8px;">🌤️</div>
        <div class="logo-name">ClimateGuard AI</div>
        <div class="logo-tagline">Weather Intelligence</div>
    </div>""", unsafe_allow_html=True)
    st.markdown('<div class="sb-section"><div class="sb-label">Settings</div>', unsafe_allow_html=True)
    simulate_mode = st.toggle("Demo Mode  (no API key)", value=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div class="page-header">
    <div class="page-hero-title">Compare Cities</div>
    <div class="page-hero-sub">Risk intelligence across multiple locations at a glance</div>
</div>""", unsafe_allow_html=True)

col_in, col_btn = st.columns([4, 1], gap="small")
with col_in:
    cities_input = st.text_input("cities_input",
        value="Mumbai, Delhi, Bangalore, Kolkata, Chennai",
        placeholder="Enter cities separated by commas...",
        label_visibility="collapsed")
with col_btn:
    st.markdown("<br>", unsafe_allow_html=True)
    compare_btn = st.button("🔍  Analyse", use_container_width=True)

if compare_btn and cities_input:
    with st.spinner("Fetching data for all cities..."):
        try:
            resp = requests.get(f"{API_BASE}/api/weather/compare",
                params={"cities":cities_input,"simulate":simulate_mode}, timeout=20)
            comp = resp.json().get("comparison",[])
        except requests.exceptions.ConnectionError:
            st.error("Backend not running. Start it with: `uvicorn backend.main:app --reload --port 8000`")
            st.stop()
        except Exception as e:
            st.error(f"Error: {e}"); st.stop()

    valid = [d for d in comp if "error" not in d]
    if not valid:
        st.error("Could not fetch data for any city."); st.stop()

    st.markdown("<br>", unsafe_allow_html=True)

    # ── City cards ──────────────────────────────────────────────────────────────
    st.markdown('<div class="sec-title">🏙️ City Comparison</div>', unsafe_allow_html=True)

    risk_cfg = {
        "Safe":    ("#10b981","rgba(16,185,129,0.1)","rgba(16,185,129,0.18)"),
        "Moderate":("#f59e0b","rgba(245,158,11,0.1)","rgba(245,158,11,0.18)"),
        "High":    ("#f97316","rgba(249,115,22,0.1)","rgba(249,115,22,0.18)"),
        "Extreme": ("#ef4444","rgba(239,68,68,0.1)","rgba(239,68,68,0.18)"),
    }
    temp_color = lambda t: "#ef4444" if t>=40 else "#f97316" if t>=35 else "#f59e0b" if t>=28 else "#38bdf8"

    cols = st.columns(len(valid), gap="small")
    for d, col in zip(valid, cols):
        with col:
            rl = d.get("risk_level","Safe")
            rc,rbg,rbd = risk_cfg.get(rl, risk_cfg["Safe"])
            tc = temp_color(d["temp"])
            rank_label = ""
            if d == valid[0]: rank_label = "⚠️ Highest Risk"
            if d == valid[-1]: rank_label = "✅ Lowest Risk"
            st.markdown(f"""
            <div class="city-card">
                {f'<div style="font-size:10px;font-weight:700;color:{rc};letter-spacing:0.1em;text-transform:uppercase;margin-bottom:8px;">{rank_label}</div>' if rank_label else ''}
                <div class="city-name">{d['city']}</div>
                <div class="city-temp" style="color:{tc};">{d['temp']}°C</div>
                <div class="city-meta">💧 {d['humidity']}%  ·  💨 {d['wind_speed']} km/h</div>
                {"<div class='city-meta'>🌫️ AQI: "+str(d['aqi'])+"</div>" if d.get('aqi') else ""}
                <div class="city-meta" style="margin-top:4px;color:#475569;">{d.get('description','')}</div>
                <div class="risk-badge" style="color:{rc};background:{rbg};border:1px solid {rbd};">
                    {d['risk_score']}/100 · {rl}
                </div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Charts ──────────────────────────────────────────────────────────────────
    df = pd.DataFrame(valid)

    left, right = st.columns([1,1], gap="large")

    with left:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.markdown('<div class="sec-title">Risk Score Ranking</div>', unsafe_allow_html=True)
        colors_list = [risk_cfg.get(rl,risk_cfg["Safe"])[0] for rl in df["risk_level"]]
        fig1 = go.Figure(go.Bar(
            x=df["city"], y=df["risk_score"],
            marker_color=colors_list, marker_line_width=0,
            text=df["risk_score"], textposition="outside",
            textfont=dict(color="#94a3b8", size=13, family="Syne"),
        ))
        fig1.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#475569", font_family="DM Sans",
            xaxis=dict(gridcolor="rgba(0,0,0,0)", tickfont_color="#64748b"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickfont_color="#475569", range=[0,115]),
            height=300, margin=dict(t=16,b=12,l=8,r=8),
        )
        st.plotly_chart(fig1, use_container_width=True, config={"displayModeBar":False})
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.markdown('<div class="sec-title">Temperature Comparison</div>', unsafe_allow_html=True)
        fig2 = go.Figure(go.Bar(
            x=df["city"], y=df["temp"],
            marker_color=[temp_color(t) for t in df["temp"]],
            marker_line_width=0,
            text=[f"{t}°C" for t in df["temp"]],
            textposition="outside",
            textfont=dict(color="#94a3b8", size=12, family="Syne"),
        ))
        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#475569", font_family="DM Sans",
            xaxis=dict(gridcolor="rgba(0,0,0,0)", tickfont_color="#64748b"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickfont_color="#475569"),
            height=300, margin=dict(t=16,b=12,l=8,r=8),
        )
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar":False})
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Humidity ────────────────────────────────────────────────────────────────
    if df.get("humidity") is not None:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.markdown('<div class="sec-title">Humidity & Wind Overview</div>', unsafe_allow_html=True)
        fig3 = go.Figure()
        fig3.add_trace(go.Bar(name="Humidity %", x=df["city"], y=df["humidity"],
                              marker_color="rgba(56,189,248,0.7)", marker_line_width=0))
        fig3.add_trace(go.Bar(name="Wind km/h", x=df["city"], y=df["wind_speed"],
                              marker_color="rgba(16,185,129,0.6)", marker_line_width=0))
        fig3.update_layout(
            barmode="group",
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#475569", font_family="DM Sans",
            xaxis=dict(gridcolor="rgba(0,0,0,0)", tickfont_color="#64748b"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickfont_color="#475569"),
            legend=dict(bgcolor="rgba(0,0,0,0)", font_color="#64748b",
                        bordercolor="rgba(255,255,255,0.06)", borderwidth=1),
            height=280, margin=dict(t=16,b=12,l=8,r=8),
        )
        st.plotly_chart(fig3, use_container_width=True, config={"displayModeBar":False})
        st.markdown('</div>', unsafe_allow_html=True)

    errors = [d for d in comp if "error" in d]
    if errors:
        st.markdown(f'<div style="margin-top:12px;font-size:12px;color:#475569;">Could not fetch: {", ".join(d["city"] for d in errors)}</div>', unsafe_allow_html=True)

else:
    st.markdown("""
    <div style="display:flex;flex-direction:column;align-items:center;justify-content:center;
                padding:80px 20px;gap:14px;text-align:center;">
        <div style="font-size:48px;">🗺️</div>
        <div style="font-family:'Syne',sans-serif;font-size:1.2rem;font-weight:700;color:#475569;">
            Enter cities above and click Analyse
        </div>
        <div style="font-size:13px;color:#334155;">Compare up to 5 cities simultaneously</div>
    </div>""", unsafe_allow_html=True)

st.markdown('<div class="footer-bar">ClimateGuard AI · Compare Cities</div>', unsafe_allow_html=True)
