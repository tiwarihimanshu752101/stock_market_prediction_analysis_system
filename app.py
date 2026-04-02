import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="StockVision Pro",
    page_icon="📈",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
body {
    background-color: #0e1117;
}

.main-title {
    font-size: 48px;
    font-weight: 800;
    color: #ffffff;
}

.subtitle {
    font-size: 20px;
    color: #9ca3af;
}

.card {
    background: #111827;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.5);
    text-align: center;
}

.metric {
    font-size: 28px;
    font-weight: bold;
    color: #22c55e;
}

.red {
    color: #ef4444;
}

.section-title {
    font-size: 26px;
    font-weight: 600;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="main-title">📊 StockVision Pro</div>
<div class="subtitle">AI-Powered Stock Market Prediction & Analysis System</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ---------------- QUICK STATS ----------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="card">
        📈 NIFTY 50 <br>
        <div class="metric">+0.82%</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        📊 SENSEX <br>
        <div class="metric">+0.65%</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        🚀 Top Gainer <br>
        <div class="metric">Reliance</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="card">
        🔻 Top Loser <br>
        <div class="metric red">HDFC Bank</div>
    </div>
    """, unsafe_allow_html=True)

# ---------------- FEATURES ----------------
st.markdown('<div class="section-title">🚀 Features</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        🤖 AI Prediction <br><br>
        Smart Buy/Sell/Hold signals based on indicators
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        📊 Technical Analysis <br><br>
        RSI, Moving Average, Momentum insights
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        📈 Market Explorer <br><br>
        Find fastest growing & weak stocks
    </div>
    """, unsafe_allow_html=True)

# ---------------- HOW TO USE ----------------
st.markdown('<div class="section-title">📌 How to Use</div>', unsafe_allow_html=True)

st.markdown("""
- 📊 **Dashboard** → Market overview  
- 🤖 **Prediction** → AI signals  
- 📉 **Analysis** → Detailed insights  
- 🔍 **Explorer** → Best/Worst stocks  
- 💼 **Portfolio** → Track your investments  
""")

st.markdown("---")

# ---------------- FOOTER ----------------
st.markdown("""
<center style='color:gray'>
Made with ❤️ | StockVision Pro © 2026
</center>
""", unsafe_allow_html=True)