import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from core.data_engine import get_stock_data

st.set_page_config(layout="wide")

st.title("📊 Smart Stock Dashboard")

# Load stocks
df = pd.read_csv("data/stocks.csv")

stock_list = df['name'].tolist()
symbol_map = dict(zip(df['name'], df['symbol']))

# =========================
# 🔍 SELECT STOCK + TIMEFRAME
# =========================
col1, col2 = st.columns([3,1])

with col1:
    stock = st.selectbox("🔍 Select Stock", stock_list)

with col2:
    timeframe = st.selectbox("⏱ Timeframe", ["5d", "1mo", "3mo", "6mo", "1y"])

symbol = symbol_map[stock]

# =========================
# 📈 FETCH DATA (SAFE)
# =========================
try:
    data = get_stock_data(symbol, timeframe)
except:
    data = None

# =========================
# 📊 MAIN DATA
# =========================
if data is not None and not data.empty and len(data) > 2:

    close = data['Close'].values.flatten()

    last_price = float(close[-1])
    prev_price = float(close[-2])

    change = last_price - prev_price
    percent = (change / prev_price) * 100 if prev_price != 0 else 0

    # METRICS
    c1, c2, c3 = st.columns(3)

    c1.metric("💰 Price", round(last_price,2))
    c2.metric("📈 Change", round(change,2), f"{round(percent,2)}%")
    c3.metric("📊 High", round(float(max(close)),2))

    # =========================
    # 📉 CHART (SAFE)
    # =========================
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=data.index,
        y=close,
        mode='lines',
        name='Price'
    ))

    fig.update_layout(
        title=f"{stock} ({timeframe})",
        template="plotly_dark",
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.error("❌ Data fetch failed or insufficient data")

# =========================
# 🔥 QUICK VIEW
# =========================
st.subheader("🔥 Quick View")

cols = st.columns(3)

for i, s in enumerate(stock_list[:6]):
    sym = symbol_map[s]

    try:
        d = get_stock_data(sym, timeframe)
    except:
        d = None

    if d is not None and not d.empty and len(d) > 2:
        close = d['Close'].values.flatten()

        last = float(close[-1])
        prev = float(close[-2])

        change = last - prev

        with cols[i % 3]:
            st.metric(s, round(last,2), round(change,2))