import streamlit as st
import pandas as pd
import numpy as np
from core.data_engine import get_stock_data
from core.indicator_engine import add_indicators

st.set_page_config(layout="wide")

st.title("🔍 Market Explorer")

# Load stocks
df = pd.read_csv("data/stocks.csv")

stock_list = df['name'].tolist()
symbol_map = dict(zip(df['name'], df['symbol']))

# =========================
# SETTINGS
# =========================
col1, col2 = st.columns(2)

with col1:
    timeframe = st.selectbox("⏱ Timeframe", ["5d", "1mo", "3mo", "6mo", "1y"])

with col2:
    top_n = st.slider("📊 Number of Stocks", 5, 20, 10)

# =========================
# SCAN MARKET
# =========================
results = []

for stock in stock_list[:top_n]:
    symbol = symbol_map[stock]

    try:
        data = get_stock_data(symbol, timeframe)
    except:
        continue

    if data is None or data.empty or len(data) < 10:
        continue

    data = add_indicators(data)

    close = data['Close'].values.flatten()

    last = float(close[-1])
    prev = float(close[-5])

    change = (last - prev) / prev

    ma_short = float(data['MA_short'].iloc[-1])
    ma_long = float(data['MA_long'].iloc[-1])
    rsi = float(data['RSI'].iloc[-1])

    # =========================
    # SCORE SYSTEM
    # =========================
    score = 0

    if ma_short > ma_long:
        score += 2
    else:
        score -= 2

    if rsi < 30:
        score += 1
    elif rsi > 70:
        score -= 1

    if change > 0:
        score += 1
    else:
        score -= 1

    # =========================
    # SIGNAL
    # =========================
    if score >= 2:
        signal = "BUY 🚀"
    elif score <= -2:
        signal = "SELL 🔻"
    else:
        signal = "HOLD ⚖️"

    results.append({
        "Stock": stock,
        "Price": round(last,2),
        "Change %": round(change*100,2),
        "RSI": round(rsi,2),
        "Score": score,
        "Signal": signal
    })

# =========================
# DISPLAY
# =========================
if results:

    result_df = pd.DataFrame(results)

    # 🔥 FAST GROWING
    st.subheader("🚀 Fast Growing Stocks")
    top_grow = result_df.sort_values(by="Change %", ascending=False).head(5)
    st.dataframe(top_grow, use_container_width=True)

    # 🔻 SELL ZONE
    st.subheader("🔻 Sell Candidates")
    sell = result_df[result_df["Signal"] == "SELL 🔻"]
    st.dataframe(sell, use_container_width=True)

    # 📊 FULL TABLE
    st.subheader("📊 Full Market Scan")
    st.dataframe(result_df.sort_values(by="Score", ascending=False), use_container_width=True)

else:
    st.warning("No data available")