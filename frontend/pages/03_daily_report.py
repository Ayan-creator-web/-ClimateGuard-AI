"""
ClimateGuard AI — Daily Report (Premium UI)
"""
import streamlit as st
import requests
import pandas as pd
import json
from datetime import datetime

st.set_page_config(page_title="Daily Report · ClimateGuard AI", page_icon="📋", layout="wide")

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
[data-testid="stCheckbox"] span{font-size:13px!important;color:#64748b!important;}
[data-testid="stButton"] button{background:linear-gradient(135deg,#0ea5e9,#0284c7)!important;color:white!important;border:none!important;border-radius:10px!important;font-family:'Syne',sans-serif!important;font-weight:700!important;padding:10px 20px!important;letter-spacing:0.04em!important;transition:all 0.2s!important;}
[data-testid="stButton"] button:hover{transform:translateY(-1px)!important;box-shadow:0 8px 24px rgba(14,165,233,0.3)!important;}
[data-testid="stDownloadButton"] button{background:rgba(16,185,129,0.1)!important;color:#34d399!important;border:1px solid rgba(16,185,129,0.25)!important;border-radius:10px!important;font-family:'Syne',sans-serif!important;font-weight:600!important;padding:10px 20px!important;transition:all 0.2s!important;}
[data-testid="stDownloadButton"] button:hover{background:rgba(16,185,129,0.18)!important;border-color:rgba(16,185,129,0.4)!important;}
hr{border-color:rgba(255,255,255,0.05)!important;margin:0!important;}
.js-plotly-plot,.js-plotly-plot .plotly{background:transparent!important;}
[data-testid="stDataFrame"]{border-radius:14px!important;overflow:hidden!important;}
[data-testid="stDataFrame"] table{background:rgba(255,255,255,0.02)!important;border-collapse:separate!important;}
[data-testid="stDataFrame"] th{background:rgba(255,255,255,0.05)!important;color:#64748b!important;font-size:11px!important;letter-spacing:0.08em!important;text-transform:uppercase!important;border-color:rgba(255,255,255,0.06)!important;}
[data-testid="stDataFrame"] td{color:#94a3b8!important;border-color:rgba(255,255,255,0.04)!important;font-size:13px!important;}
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
.report-hero{background:linear-gradient(130deg,rgba(14,165,233,0.07),rgba(16,185,129,0.04));border:1px solid rgba(14,165,233,0.13);border-radius:22px;padding:28px 30px;margin-bottom:20px;}
.rh-city{font-family:'Syne',sans-serif;font-size:1.6rem;font-weight:800;color:#f1f5f9;letter-spacing:-0.03em;}
.rh-meta{font-size:13px;color:#475569;margin-top:5px;}
.tip-row{background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.06);border-left:3px solid #0ea5e9;border-radius:0 12px 12px 0;padding:13px 17px;margin:7px 0;font-size:13.5px;color:#94a3b8;line-height:1.55;}
.fc-table-row{display:flex;align-items:center;justify-content:space-between;padding:12px 18px;border-radius:11px;margin:5px 0;background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.05);font-size:13px;transition:background 0.2s;}
.fc-table-row:hover{background:rgba(255,255,255,0.04);}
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
    city = st.text_input("city_input", value="Kolkata", placeholder="Enter city...", label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="sb-section"><div class="sb-label">Data Source</div>', unsafe_allow_html=True)
    simulate_mode = st.toggle("Demo Mode  (no API key)", value=True)
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<hr style="margin:8px 0;">', unsafe_allow_html=True)
    st.markdown('<div class="sb-section"><div class="sb-label">Actions</div>', unsafe_allow_html=True)
    generate_btn = st.button("📊  Generate Report", use_container_width=True)
    save_disk = st.checkbox("💾  Save to disk")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div class="page-header">
    <div class="page-hero-title">Daily Report</div>
    <div class="page-hero-sub">Complete weather intelligence report with forecast and download</div>
</div>""", unsafe_allow_html=True)

if not generate_btn:
    st.markdown("""
    <div style="display:flex;flex-direction:column;align-items:center;justify-content:center;
                padding:90px 20px;gap:14px;text-align:center;">
        <div style="font-size:52px;">📋</div>
        <div style="font-family:'Syne',sans-serif;font-size:1.2rem;font-weight:700;color:#475569;">
            Select a city and click Generate Report
        </div>
        <div style="font-size:13px;color:#475569;">Download JSON, save CSV, or share the full report</div>
    </div>""", unsafe_allow_html=True)
    st.stop()

with st.spinner("Generating your report..."):
    try:
        resp = requests.get(f"{API_BASE}/api/weather/current",
            params={"city":city,"simulate":simulate_mode,"save_report":save_disk}, timeout=15)
        data = resp.json()
        fc_data = requests.get(f"{API_BASE}/api/weather/forecast",
            params={"city":city,"days":5,"simulate":simulate_mode}, timeout=15).json().get("forecast",[])
    except requests.exceptions.ConnectionError:
        st.error("Backend not running. Start with: `uvicorn backend.main:app --reload --port 8000`")
        st.stop()
    except Exception as e:
        st.error(f"Error: {e}"); st.stop()

w    = data["weather"]
risk = data["risk"]
level_hex = {"Safe":"#10b981","Moderate":"#f59e0b","High":"#f97316","Extreme":"#ef4444"}
lc = level_hex.get(risk["level"],"#10b981")
mode_txt = "Simulation" if w.get("mode")=="simulation" else "Live API"

# ── Report hero ────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="report-hero">
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;">
        <div>
            <div class="rh-city">📍 {data.get('city',city)}, {w.get('country','')}</div>
            <div class="rh-meta">{datetime.now().strftime('%A, %d %B %Y · %I:%M %p')} · {mode_txt}</div>
        </div>
        <div style="text-align:right;">
            <div style="font-family:'Syne',sans-serif;font-size:2.8rem;font-weight:800;
                        color:{lc};line-height:1;letter-spacing:-0.04em;">{risk['score']}/100</div>
            <div style="font-size:12px;color:#475569;margin-top:3px;">Risk Level: <b style="color:{lc};">{risk['level']}</b></div>
        </div>
    </div>
</div>""", unsafe_allow_html=True)

# ── Current conditions ─────────────────────────────────────────────────────────
st.markdown('<div class="sec-title">🌡️ Current Conditions</div>', unsafe_allow_html=True)
c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("Temperature",   f"{w['temp']}°C")
c2.metric("Feels Like",    f"{w['feels_like']}°C")
c3.metric("Humidity",      f"{w['humidity']}%")
c4.metric("Wind Speed",    f"{w['wind_speed']} km/h")
c5.metric("Rain Prob.",    f"{w['precipitation_prob']:.0f}%")

st.markdown("<br>", unsafe_allow_html=True)

r1,r2,r3,r4 = st.columns(4)
r1.metric("AQI",        str(w.get("aqi") or "—"))
r2.metric("Visibility", f"{w.get('visibility','—')} km")
r3.metric("Pressure",   f"{w.get('pressure','—')} hPa")
r4.metric("Condition",  w.get("description","—"))

st.markdown("<br>", unsafe_allow_html=True)

main_col, side_col = st.columns([1,1], gap="large")

# ── Risk breakdown ─────────────────────────────────────────────────────────────
with main_col:
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown('<div class="sec-title">Risk Breakdown</div>', unsafe_allow_html=True)
    if risk.get("breakdown"):
        for factor, pts in sorted(risk["breakdown"].items(), key=lambda x: -x[1]):
            pct = int(pts/35*100)
            clr = "#ef4444" if pts>=30 else "#f97316" if pts>=20 else "#f59e0b" if pts>=10 else "#10b981"
            st.markdown(f"""
            <div style="margin:10px 0;">
                <div style="display:flex;justify-content:space-between;margin-bottom:5px;">
                    <span style="font-size:13px;color:#94a3b8;">{factor}</span>
                    <span style="font-family:'Syne',sans-serif;font-size:13px;font-weight:700;color:{clr};">{pts} pts</span>
                </div>
                <div style="background:rgba(255,255,255,0.04);border-radius:100px;height:6px;overflow:hidden;">
                    <div style="background:{clr};height:100%;width:{pct}%;border-radius:100px;
                                transition:width 0.6s ease;"></div>
                </div>
            </div>""", unsafe_allow_html=True)
    else:
        st.markdown('<div style="color:#10b981;font-size:14px;padding:20px 0;">✅ No risk factors detected.</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── Recommendations ────────────────────────────────────────────────────────────
with side_col:
    st.markdown('<div class="glass-panel" style="height:100%">', unsafe_allow_html=True)
    st.markdown('<div class="sec-title">Recommendations</div>', unsafe_allow_html=True)
    for tip in risk.get("recommendations",[]):
        st.markdown(f'<div class="tip-row">{tip}</div>', unsafe_allow_html=True)
    if not risk.get("recommendations"):
        st.markdown('<div class="tip-row">✅ No special precautions needed today.</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── 5-day forecast table ───────────────────────────────────────────────────────
if fc_data:
    st.markdown('<div class="sec-title">📅 5-Day Forecast</div>', unsafe_allow_html=True)
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)

    risk_cfg = {"Safe":("#10b981","rgba(16,185,129,0.1)"),"Moderate":("#f59e0b","rgba(245,158,11,0.1)"),
                "High":("#f97316","rgba(249,115,22,0.1)"),"Extreme":("#ef4444","rgba(239,68,68,0.1)")}

    hdr = """<div style="display:flex;justify-content:space-between;padding:8px 18px;margin-bottom:4px;">
        <span style="font-size:9.5px;font-weight:700;color:#475569;letter-spacing:0.14em;text-transform:uppercase;flex:1.5;">Date</span>
        <span style="font-size:9.5px;font-weight:700;color:#475569;letter-spacing:0.14em;text-transform:uppercase;flex:2;">Condition</span>
        <span style="font-size:9.5px;font-weight:700;color:#475569;letter-spacing:0.14em;text-transform:uppercase;flex:1;text-align:center;">High</span>
        <span style="font-size:9.5px;font-weight:700;color:#475569;letter-spacing:0.14em;text-transform:uppercase;flex:1;text-align:center;">Low</span>
        <span style="font-size:9.5px;font-weight:700;color:#475569;letter-spacing:0.14em;text-transform:uppercase;flex:1.5;text-align:right;">Risk</span>
    </div>"""
    st.markdown(hdr, unsafe_allow_html=True)

    for i,day in enumerate(fc_data):
        rl = day.get("risk_level","Safe")
        rc,rbg = risk_cfg.get(rl,("#10b981","rgba(16,185,129,0.1)"))
        dlabel = "Today" if i==0 else datetime.strptime(day["date"],"%Y-%m-%d").strftime("%a, %d %b")
        st.markdown(f"""
        <div class="fc-table-row">
            <span style="flex:1.5;color:#94a3b8;font-weight:500;">{dlabel}</span>
            <span style="flex:2;color:#64748b;font-size:12px;">{day['description']}</span>
            <span style="flex:1;text-align:center;color:#f97316;font-family:'Syne',sans-serif;font-weight:700;">{day['temp_max']:.1f}°</span>
            <span style="flex:1;text-align:center;color:#38bdf8;font-size:12px;">{day['temp_min']:.1f}°</span>
            <span style="flex:1.5;text-align:right;">
                <span style="color:{rc};background:{rbg};padding:3px 10px;border-radius:100px;
                             font-size:11px;font-weight:700;">{day['risk_score']} · {rl}</span>
            </span>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Download ────────────────────────────────────────────────────────────────────
st.markdown('<div class="sec-title">⬇️ Download Report</div>', unsafe_allow_html=True)
report_json = json.dumps({
    "generated_at": datetime.now().isoformat(),
    "city": data.get("city",city),
    "weather": w, "risk": risk, "forecast": fc_data,
}, indent=2)

dl_col, info_col = st.columns([1,2], gap="large")
with dl_col:
    st.download_button(
        label="📥  Download as JSON",
        data=report_json,
        file_name=f"climateguard_{city.lower().replace(' ','_')}_{datetime.now().strftime('%Y%m%d')}.json",
        mime="application/json", use_container_width=True,
    )
with info_col:
    if save_disk and data.get("report_csv"):
        st.markdown(f"""
        <div style="background:rgba(16,185,129,0.05);border:1px solid rgba(16,185,129,0.17);
                    border-radius:12px;padding:14px 18px;font-size:13px;color:#34d399;">
            ✅ Saved to disk:<br>
            <code style="color:#6ee7b7;font-size:11px;">{data['report_csv']}</code>
        </div>""", unsafe_allow_html=True)

st.markdown('<div class="footer-bar">ClimateGuard AI · Daily Report</div>', unsafe_allow_html=True)
