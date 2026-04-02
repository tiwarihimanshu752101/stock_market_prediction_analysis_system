import streamlit as st
import pandas as pd
from core.data_engine import get_stock_data
from core.indicator_engine import add_indicators
from core.prediction_engine import predict
from ui.charts import plot_chart

st.title("🔮 AI Stock Prediction")

# Load stock list
df = pd.read_csv("data/stocks.csv")

# Select stock
stock = st.selectbox("Select Stock", df['name'])
symbol = df[df['name'] == stock]['symbol'].values[0]

# Select timeframe
period = st.selectbox("Select Timeframe", ["1mo", "3mo", "6mo", "1y"])

# Fetch data
with st.spinner("Analyzing market data..."):
    data = get_stock_data(symbol, period)

# Prediction logic
if data is not None:
    data = add_indicators(data)

    # 👉 Direct prediction (NO blocking condition)
    signal, confidence, reasons = predict(data)

    # Show metrics
    col1, col2 = st.columns(2)
    col1.metric("Signal", signal)
    col2.metric("Confidence", f"{confidence}%")

    # Show chart
    st.plotly_chart(plot_chart(data), use_container_width=True)

    # Show reasoning
    st.subheader("🧠 Why this prediction?")
    for r in reasons:
        st.markdown(f"✔ {r}")

else:
    st.error("Failed to fetch stock data. Try another stock.")