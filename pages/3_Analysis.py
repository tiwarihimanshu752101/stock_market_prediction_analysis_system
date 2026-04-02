import streamlit as st
import pandas as pd
import numpy as np
from core.data_engine import get_stock_data
from core.indicator_engine import add_indicators

st.title("📊 Stock Analysis")

# Load stock list
df = pd.read_csv("data/stocks.csv")

stock_list = df['name'].tolist()
symbol_map = dict(zip(df['name'], df['symbol']))

stock = st.selectbox("Search Stock", stock_list)
symbol = symbol_map[stock]

# SAFE VALUE
def val(x):
    try:
        return float(x)
    except:
        try:
            return float(x.values[0])
        except:
            return 0.0

# Fetch data
data = get_stock_data(symbol, "1y")

if data is not None:
    data = add_indicators(data)

    st.subheader(f"Analysis for {stock}")

    last = data.iloc[-1]

    close = val(last['Close'])
    ma20 = val(last['MA_short'])
    ma50 = val(last['MA_long'])
    rsi = val(last['RSI'])

    st.write(f"💰 Current Price: {round(close,2)}")

    st.subheader("📌 Key Insights")

    insights = []

    # =========================
    # 1. TREND STRENGTH
    # =========================
    trend_strength = (ma20 - ma50) / ma50

    if trend_strength > 0.05:
        insights.append("🚀 Strong Uptrend (High bullish momentum)")
    elif trend_strength > 0:
        insights.append("📈 Mild Uptrend")
    elif trend_strength < -0.05:
        insights.append("🔻 Strong Downtrend")
    else:
        insights.append("📉 Weak Downtrend / Sideways")

    # =========================
    # 2. RSI ANALYSIS
    # =========================
    if rsi > 75:
        insights.append("⚠️ Extremely Overbought (High crash risk)")
    elif rsi > 60:
        insights.append("📊 Bullish Zone")
    elif rsi < 25:
        insights.append("🟢 Extremely Oversold (Bounce possible)")
    elif rsi < 40:
        insights.append("📉 Bearish Zone")
    else:
        insights.append("⚖️ Neutral RSI")

    # =========================
    # 3. MOMENTUM (LAST 10 DAYS)
    # =========================
    prices = data['Close'].values.flatten()

    if len(prices) > 10:
        momentum = (prices[-1] - prices[-10]) / prices[-10]

        if momentum > 0.08:
            insights.append("🔥 Strong Buying Momentum")
        elif momentum > 0:
            insights.append("📈 Positive Momentum")
        elif momentum < -0.08:
            insights.append("💥 Strong Selling Pressure")
        else:
            insights.append("📉 Weak Momentum")

    # =========================
    # 4. VOLATILITY
    # =========================
    returns = np.diff(prices) / prices[:-1]
    vol = np.std(returns)

    if vol > 0.04:
        insights.append("⚡ Very High Volatility (Risky)")
    elif vol > 0.02:
        insights.append("⚠️ Moderate Volatility")
    else:
        insights.append("📊 Low Volatility (Stable)")

    # =========================
    # 5. BREAKOUT DETECTION
    # =========================
    high_30 = max(prices[-30:])
    low_30 = min(prices[-30:])

    if close >= high_30:
        insights.append("🚀 Breakout Above Resistance (Bullish)")
    elif close <= low_30:
        insights.append("💥 Breakdown Below Support (Bearish)")
    else:
        insights.append("📦 Trading in Range")

    # =========================
    # 6. FINAL SMART SUMMARY
    # =========================
    score = 0

    if trend_strength > 0: score += 1
    if rsi < 70: score += 1
    if momentum > 0: score += 1

    if score >= 3:
        final = "🟢 Strong Buy Signal"
    elif score == 2:
        final = "🟡 Hold / Watch"
    else:
        final = "🔴 Weak / Sell Zone"

    st.subheader("🧠 Final Verdict")
    st.success(final)

    # Show insights
    for i in insights:
        st.markdown(f"✔ {i}")

else:
    st.error("Data fetch failed")