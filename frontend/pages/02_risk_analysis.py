"""
ClimateGuard AI — Risk Analysis (Premium UI)
"""
import streamlit as st
import requests
import plotly.graph_objects as go

st.set_page_config(page_title="Risk Analysis · ClimateGuard AI", page_icon="⚠️", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');
html,body,[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:#050a14!important;font-family:'DM Sans',sans-serif!important;color:#e2e8f0!important;}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#07101f,#050a14)!important;border-right:1px solid rgba(14,165,233,0.1)!important;}
#MainMenu,footer,header,[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important;}
::-webkit-scrollbar{width:3px;}::-webkit-scrollbar-thumb{background:rgba(14,165,233,0.25);border-radius:4px;}
[data-testid="stTextInput"] input{background:rgba(255,255,255,0.03)!important;border:1px solid rgba(255,255,255,0.09)!important;border-radius:10px!important;color:#e2e8f0!important;font-family:'DM Sans',sans-serif!important;padding:10px 14px!important;}
[data-testid="stTextInput"] input:focus{border-color:rgba(14,165,233,0.45)!important;box-shadow:0 0 0 3px rgba(14,165,233,0.07)!important;}
[data-testid="stMetric"]{background:rgba(255,255,255,0.025)!important;border:1px solid rgba(255,255,255,0.07)!important;border-radius:16px!important;padding:18px 20px!important;}
[data-testid="stMetricLabel"]>div{font-size:11px!important;font-weight:600!important;color:#475569!important;letter-spacing:0.08em!important;text-transform:uppercase!important;}
[data-testid="stMetricValue"]>div{font-family:'Syne',sans-serif!important;font-size:1.45rem!important;font-weight:700!important;color:#f1f5f9!important;}
[data-testid="stToggle"] span{font-size:13px!important;color:#64748b!important;}
hr{border-color:rgba(255,255,255,0.05)!important;margin:0!important;}
.js-plotly-plot,.js-plotly-plot .plotly{background:transparent!important;}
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
.glass-panel{background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.06);border-radius:20px;padding:24px;position:relative;overflow:hidden;}
.glass-panel::before{content:'';position:absolute;top:0;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,rgba(255,255,255,0.08),transparent);}
.p-card{background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.06);border-radius:13px;padding:16px 20px;margin:7px 0;display:flex;align-items:center;gap:14px;transition:background 0.2s;}
.p-card:hover{background:rgba(255,255,255,0.04);}
.p-card.danger{border-color:rgba(239,68,68,0.22);background:rgba(239,68,68,0.03);}
.p-card.safe{border-color:rgba(16,185,129,0.17);background:rgba(16,185,129,0.02);}
.table-row{display:flex;align-items:center;justify-content:space-between;padding:12px 16px;border-radius:10px;margin:4px 0;background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.05);font-size:13px;}
.table-row:hover{background:rgba(255,255,255,0.04);}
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
    st.markdown('<div class="sb-section"><div class="sb-label">Location</div>', unsafe_allow_html=True)
    city = st.text_input("city_input", value="Delhi", placeholder="Enter city...", label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="sb-section"><div class="sb-label">Data Source</div>', unsafe_allow_html=True)
    simulate_mode = st.toggle("Demo Mode  (no API key)", value=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div class="page-header">
    <div class="page-hero-title">Risk Analysis</div>
    <div class="page-hero-sub">Deep-dive into weather risk factors and personalised alerts</div>
</div>""", unsafe_allow_html=True)

with st.spinner("Loading risk analysis..."):
    try:
        resp = requests.get(f"{API_BASE}/api/weather/current",
            params={"city":city,"simulate":simulate_mode}, timeout=15)
        data = resp.json()
    except requests.exceptions.ConnectionError:
        st.error("Backend not running. Start with: `uvicorn backend.main:app --reload --port 8000`")
        st.stop()
    except Exception as e:
        st.error(f"Error: {e}"); st.stop()

risk = data["risk"]
w    = data["weather"]
score = risk["score"]
level = risk["level"]
level_hex = {"Safe":"#10b981","Moderate":"#f59e0b","High":"#f97316","Extreme":"#ef4444"}
lc = level_hex.get(level,"#10b981")

# ── Metrics ────────────────────────────────────────────────────────────────────
c1,c2,c3,c4 = st.columns(4)
c1.metric("🎯 Risk Score",  f"{score}/100")
c2.metric("📊 Risk Level",  level)
c3.metric("🌡️ Temperature", f"{w['temp']}°C")
c4.metric("🌫️ AQI",         str(w.get("aqi") or "—"))

st.markdown("<br>", unsafe_allow_html=True)

left, right = st.columns([1,1], gap="large")

# ── Radar chart ────────────────────────────────────────────────────────────────
with left:
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown('<div class="sec-title">Weather Risk Radar</div>', unsafe_allow_html=True)

    cats = ["Heat","Rain","Wind","Humidity","AQI","UV","Visibility"]
    vals = [
        min(100, max(0, (w["temp"]-20)/30*100)),
        min(100, w["precipitation_prob"]),
        min(100, w["wind_speed"]/80*100),
        min(100, w["humidity"]),
        min(100, (w.get("aqi") or 0)/300*100),
        min(100, (w.get("uv_index") or 0)/12*100),
        min(100, max(0, (10-(w.get("visibility") or 10))/10*100)),
    ]

    fig_r = go.Figure(go.Scatterpolar(
        r=vals+[vals[0]], theta=cats+[cats[0]],
        fill="toself",
        fillcolor=f"rgba({','.join(str(int(lc[i:i+2],16)) for i in (1,3,5))},0.15)",
        line=dict(color=lc, width=2.5),
        marker=dict(color=lc, size=6),
        name="Risk Profile",
    ))
    fig_r.update_layout(
        polar=dict(
            bgcolor="rgba(255,255,255,0.02)",
            radialaxis=dict(visible=True,range=[0,100],gridcolor="rgba(255,255,255,0.07)",
                            color="#1e293b",tickfont=dict(color="#334155",size=9)),
            angularaxis=dict(gridcolor="rgba(255,255,255,0.07)",color="#475569",
                             tickfont=dict(color="#64748b",size=12)),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="#64748b",font_family="DM Sans",
        showlegend=False, height=360, margin=dict(t=20,b=20,l=20,r=20),
    )
    st.plotly_chart(fig_r, use_container_width=True, config={"displayModeBar":False})
    st.markdown('</div>', unsafe_allow_html=True)

# ── Persona alerts ─────────────────────────────────────────────────────────────
with right:
    st.markdown('<div class="glass-panel" style="height:100%">', unsafe_allow_html=True)
    st.markdown('<div class="sec-title">Who Should Be Careful Today</div>', unsafe_allow_html=True)

    icons_map = {"Traveler":"✈️","Farmer":"🌾","Cyclist/Biker":"🚴",
                 "Elderly Person":"👴","Asthma Patient":"🫁","Parent/Child":"👨‍👧"}

    for pname, alert in risk.get("persona_alerts",{}).items():
        is_alert = "⚠️" in alert
        cls  = "danger" if is_alert else "safe"
        icon = icons_map.get(pname,"👤")
        body = alert.replace("⚠️ Alert: ","").replace("✅ No significant risk for your profile today.","Safe today.")
        bc   = "#ef4444" if is_alert else "#10b981"
        bbg  = "rgba(239,68,68,0.1)" if is_alert else "rgba(16,185,129,0.1)"
        btxt = "⚠ Risk" if is_alert else "✓ Safe"
        st.markdown(f"""
        <div class="p-card {cls}">
            <div style="font-size:22px;flex-shrink:0;">{icon}</div>
            <div style="flex:1;min-width:0;">
                <div style="font-size:10px;font-weight:700;color:#334155;letter-spacing:0.1em;text-transform:uppercase;margin-bottom:3px;">{pname}</div>
                <div style="font-size:13px;color:#94a3b8;line-height:1.4;">{body}</div>
            </div>
            <div style="font-size:10px;font-weight:700;color:{bc};background:{bbg};
                        padding:3px 10px;border-radius:100px;white-space:nowrap;">{btxt}</div>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Scoring table ──────────────────────────────────────────────────────────────
st.markdown('<div class="sec-title">How The Risk Score Is Calculated</div>', unsafe_allow_html=True)
st.markdown('<div class="glass-panel">', unsafe_allow_html=True)

factors = [
    ("🌡️","Extreme Heat","> 40°C","35 pts","#ef4444"),
    ("🌡️","High Heat","> 35°C","20 pts","#f97316"),
    ("🌧️","Heavy Rain","> 70% probability","25 pts","#38bdf8"),
    ("💨","Strong Wind","> 50 km/h","15 pts","#a78bfa"),
    ("💧","High Humidity","> 85%","10 pts","#34d399"),
    ("🌫️","Poor AQI","> 150","20 pts","#fbbf24"),
    ("☀️","High UV Index","> 8","10 pts","#fb923c"),
    ("👁️","Low Visibility","< 2 km","15 pts","#94a3b8"),
]
hdr = """
<div style="display:flex;align-items:center;justify-content:space-between;
            padding:8px 16px;margin-bottom:6px;">
    <div style="font-size:9.5px;font-weight:700;color:#475569;letter-spacing:0.14em;text-transform:uppercase;flex:2;">Factor</div>
    <div style="font-size:9.5px;font-weight:700;color:#475569;letter-spacing:0.14em;text-transform:uppercase;flex:2;">Threshold</div>
    <div style="font-size:9.5px;font-weight:700;color:#475569;letter-spacing:0.14em;text-transform:uppercase;flex:1;text-align:right;">Score</div>
</div>"""
st.markdown(hdr, unsafe_allow_html=True)

for ico,name,thresh,pts,clr in factors:
    active = name in risk.get("breakdown",{})
    bg = f"rgba({','.join(str(int(clr[1:][i:i+2],16)) for i in (0,2,4))},0.07)" if active else "rgba(255,255,255,0.02)"
    bd = f"rgba({','.join(str(int(clr[1:][i:i+2],16)) for i in (0,2,4))},0.2)"   if active else "rgba(255,255,255,0.05)"
    check = f"<span style='color:{clr};font-weight:700;'>✓ Active</span>" if active else "<span style='color:#475569;'>—</span>"
    st.markdown(f"""
    <div class="table-row" style="background:{bg};border-color:{bd};">
        <div style="flex:2;display:flex;align-items:center;gap:8px;">
            <span>{ico}</span>
            <span style="color:{'#e2e8f0' if active else '#64748b'};font-weight:{'500' if active else '400'};">{name}</span>
        </div>
        <div style="flex:2;color:#475569;font-size:12px;">{thresh}</div>
        <div style="flex:1;text-align:right;">
            <span style="color:{clr};font-family:'Syne',sans-serif;font-weight:700;">{pts}</span>
            &nbsp;&nbsp;{check}
        </div>
    </div>""", unsafe_allow_html=True)

st.markdown("""
<div style="margin-top:20px;padding:16px;background:rgba(255,255,255,0.02);border-radius:12px;
            border:1px solid rgba(255,255,255,0.05);">
    <div style="font-size:11px;color:#475569;margin-bottom:8px;font-weight:600;letter-spacing:0.06em;text-transform:uppercase;">Score Levels</div>
    <div style="display:flex;gap:12px;flex-wrap:wrap;">
        <span style="font-size:12px;color:#10b981;">🟢 0–20 Safe</span>
        <span style="font-size:12px;color:#f59e0b;">🟡 21–40 Moderate</span>
        <span style="font-size:12px;color:#f97316;">🟠 41–70 High</span>
        <span style="font-size:12px;color:#ef4444;">🔴 71–100 Extreme</span>
    </div>
</div>""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="footer-bar">ClimateGuard AI · Risk Analysis</div>', unsafe_allow_html=True)
