
import streamlit as st
import joblib
from datetime import timedelta, datetime
import os

st.set_page_config(page_title="Gas Tracker - Smart LPG Monitor", page_icon="🟢", layout="wide")

st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
  .stApp { 
    background: #F7FBF8 !important;
    font-family: 'Inter', sans-serif;
  }
  /* Labels */
  .stSlider label, .stDateInput label, div[data-testid="stWidgetLabel"] p {
    color: #1A2E1F !important; font-weight: 700 !important; font-size: 14px !important;
  }
  /* Slider green */
  div[data-baseweb="slider"] > div > div > div { background: #16A34A !important; }
  div[data-baseweb="slider"] div[role="slider"] {
    background: #16A34A !important; border: 2px solid white !important; box-shadow: 0 0 0 3px #16A34A !important;
  }
  h1, h2, h3 { color: #14532D !important; font-weight: 800 !important; }
  
  .convert-box { 
    background: #DCFCE7; 
    padding: 14px 16px; 
    border-radius: 12px; 
    border-left: 6px solid #16A34A; 
    color: #14532D;
    font-size: 14px;
  }
  .convert-box b { color: #15803D; }
  
  .result-card { 
    background: linear-gradient(135deg, #14532D 0%, #16A34A 50%, #22C55E 100%); 
    padding: 32px; 
    border-radius: 20px; 
    text-align: center;
    box-shadow: 0 10px 25px rgba(22,163,74,0.3);
  }
  .result-card * { color: white !important; }
  
  .metric-box { 
    background: white; 
    border: 1px solid #BBF7D0; 
    border-radius: 14px; 
    padding: 16px; 
    text-align: center;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
  }
  .metric-box b { color: #14532D; font-size: 18px; }
  .metric-box small { color: #5B7A62; }
  
  .gauge-box { 
    background: white; 
    border: 1.5px solid #BBF7D0; 
    border-radius: 16px; 
    padding: 20px; 
    margin-top: 12px;
  }
  
  .stButton > button { 
    background: #16A34A !important; 
    color: white !important; 
    border-radius: 12px !important; 
    font-weight: 700 !important;
    padding: 12px !important;
    border: none !important;
    box-shadow: 0 4px 12px rgba(22,163,74,0.25) !important;
  }
  .stButton > button:hover { background: #15803D !important; }
  
  .info-card { background: #F0FDF4; border-radius: 12px; padding: 12px; border: 1px dashed #86EFAC; }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    for p in ["models/gas_tracker_kg_cook_model.joblib", "gas_predictor_model.joblib", "gas_tracker_kg_cook_model.joblib"]:
        if os.path.exists(p):
            return joblib.load(p)
    return None

model = load_model()

# Header
st.markdown('<div style="display:flex; align-items:center; gap:14px; margin-bottom:6px;"><div style="background:#16A34A; width:48px; height:48px; border-radius:14px; display:flex; align-items:center; justify-content:center; font-size:24px;">⛽</div><div><h1 style="margin:0; font-size:32px;">GAS TRACKER</h1><div style="color:#5B7A62; font-size:13px; font-weight:600; letter-spacing:0.5px;">SMART LPG LIFESPAN PREDICTOR • AUG 26 - SEP 19, 2026</div></div></div>', unsafe_allow_html=True)
st.markdown("---")

col1, col2 = st.columns([1, 1.35], gap="large")

with col1:
    st.subheader("⛽ Gas Details")
    amount = st.slider("Amount Paid (₦)", 500, 25000, 5200, step=500)
    price = st.slider("Price per Kg (₦)", 500, 2500, 1000, step=50)
    kg_calc = amount / price
    st.markdown(f'<div class="convert-box">Converted: ₦{amount:,} ÷ ₦{price:,} = <b>{kg_calc:.2f} kg</b></div>', unsafe_allow_html=True)
    st.write("")
    gas_kg = st.slider("Gas Filled (kg)", 0.5, 12.5, float(round(kg_calc*2)/2), step=0.5, help="Supported: 1, 2, 3, 4.5, 5, 6.5, 8, 12 kg")
    filled_date = st.date_input("Gas Filled Date", datetime(2026,9,19).date(), min_value=datetime(2026,8,26).date(), max_value=datetime(2026,9,19).date())
    daily_mins = st.slider("Avg Daily Cooking (mins)", 10, 150, 30, step=5, help="10-20m=15d, 30m=12d, 60m=6.5d, 100m+=2d max for 1kg")
    sessions = st.slider("Sessions Per Day", 1, 4, 2, step=1, help="How many times you cook per day")

    predict = st.button("🔮 Predict Finish Date", use_container_width=True)

with col2:
    st.subheader("📊 How It Works - Real Life Logic")
    st.markdown("""
    <div class="gauge-box">
    <div style="display:grid; grid-template-columns: 1fr 1fr; gap:12px;">
        <div class="info-card">
            <b style="color:#14532D;">For 1kg Gas:</b><br>
            <span style="font-size:13px; line-height:1.8;">
            🕒 10-20 mins/day → <b>14-15 days</b><br>
            🕒 30 mins/day → <b>11-13 days</b><br>
            🕒 60 mins/day → <b>6-7 days</b><br>
            🔥 100-120 mins → <b>≤2 days</b><br>
            🔥 150 mins → <b>~1.2 days</b>
            </span>
        </div>
        <div class="info-card">
            <b style="color:#14532D;">Project Details:</b><br>
            <span style="font-size:13px; line-height:1.8;">
            📅 Window: <b>26 Aug - 19 Sep 2026</b><br>
            🏠 Houses: <b>3000</b> (hoc- names)<br>
            ⚖️ Kg: 1, 2, 3, 4.5, 5, 6.5, 8, 12<br>
            🎯 Focus: 1,2,3,5,6,12 kg<br>
            🤖 Model: RF 4-features<br>
            ✅ MAE ~2.1 days
            </span>
        </div>
    </div>
    <div style="margin-top:14px; background:#DCFCE7; padding:10px 14px; border-radius:10px; font-size:13px; color:#14532D;">
    💡 <b>Try it:</b> Set 1kg → slide daily cooking to 30, then 60, then 100. Watch days drop from 12 → 6 → 2!
    </div>
    </div>
    """, unsafe_allow_html=True)

if predict:
    gas_div = (gas_kg * 100 / daily_mins) if daily_mins>0 else 0
    try:
        if model is not None:
            if model.n_features_in_ == 4:
                base_pred = model.predict([[gas_kg, daily_mins, sessions, gas_div]])[0]
            else:
                base_pred = model.predict([[gas_kg, daily_mins]])[0]
        else:
            base_pred = 10
    except:
        base_pred = 10

    final_pred = max(1, base_pred)
    pred_int = int(round(final_pred))
    finish = filled_date + timedelta(days=pred_int)

    st.markdown("---")
    st.markdown(f"""
    <div class="result-card">
        <div style="letter-spacing:2px; font-size:12px; opacity:0.9;">🔥 GAS WILL FINISH ON</div>
        <div style="font-size:36px; font-weight:900; margin:12px 0;">{finish.strftime('%A, %d %B %Y')}</div>
        <div style="font-size:15px; background:rgba(255,255,255,0.18); display:inline-block; padding:6px 14px; border-radius:20px;">{pred_int} days • {gas_kg}kg • {daily_mins} mins/day • {sessions} sessions</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    c1,c2,c3,c4 = st.columns(4)
    with c1: st.markdown(f'<div class="metric-box"><b>{gas_kg}kg</b><br><small>Gas Filled</small></div>', unsafe_allow_html=True)
    with c2: st.markdown(f'<div class="metric-box"><b>{daily_mins} min</b><br><small>Daily Use</small></div>', unsafe_allow_html=True)
    with c3: st.markdown(f'<div class="metric-box"><b>{pred_int} Days</b><br><small>Finishes {finish.strftime("%d %b")}</small></div>', unsafe_allow_html=True)
    with c4: st.markdown(f'<div class="metric-box"><b>₦{amount:,}</b><br><small>Paid</small></div>', unsafe_allow_html=True)

    st.markdown(f"""
    <div class="gauge-box">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
            <b style="color:#14532D;">⛽ Gas Lifespan Gauge</b>
            <span style="background:#DCFCE7; color:#14532D; padding:4px 10px; border-radius:12px; font-size:12px; font-weight:700;">{pred_int} days left</span>
        </div>
        <div style="background:#E5E7EB; border-radius:10px; height:18px; overflow:hidden;">
            <div style="background: linear-gradient(90deg, #16A34A, #22C55E); width:100%; height:100%; border-radius:10px;"></div>
        </div>
        <div style="margin-top:8px; font-size:12px; color:#5B7A62;">Filled {filled_date.strftime('%d %b %Y')} → Finish {finish.strftime('%d %b %Y')} • Cooking {daily_mins} mins in {sessions} sessions daily</div>
    </div>
    """, unsafe_allow_html=True)
