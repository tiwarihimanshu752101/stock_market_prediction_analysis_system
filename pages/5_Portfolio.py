import streamlit as st
import pandas as pd
from core.data_engine import get_stock_data

st.set_page_config(layout="wide")

st.title("💼 My Portfolio")

# =========================
# SESSION STORAGE
# =========================
if "portfolio" not in st.session_state:
    st.session_state.portfolio = []

# Load stocks
df = pd.read_csv("data/stocks.csv")

stock_list = df['name'].tolist()
symbol_map = dict(zip(df['name'], df['symbol']))

# =========================
# ADD STOCK
# =========================
st.subheader("➕ Add Stock")

col1, col2, col3 = st.columns(3)

with col1:
    stock = st.selectbox("Select Stock", stock_list)

with col2:
    qty = st.number_input("Quantity", min_value=1, value=1)

with col3:
    buy_price = st.number_input("Buy Price", min_value=1.0)

if st.button("Add to Portfolio"):
    st.session_state.portfolio.append({
        "Stock": stock,
        "Symbol": symbol_map[stock],
        "Qty": qty,
        "Buy Price": buy_price
    })
    st.success(f"{stock} added!")

# =========================
# SHOW PORTFOLIO
# =========================
st.subheader("📊 Portfolio Overview")

if st.session_state.portfolio:

    data_list = []
    total_investment = 0
    total_current = 0

    for item in st.session_state.portfolio:

        try:
            data = get_stock_data(item["Symbol"], "5d")
        except:
            continue

        if data is None or data.empty:
            continue

        current_price = float(data['Close'].values.flatten()[-1])

        investment = item["Qty"] * item["Buy Price"]
        current_value = item["Qty"] * current_price

        profit = current_value - investment
        percent = (profit / investment) * 100 if investment != 0 else 0

        total_investment += investment
        total_current += current_value

        data_list.append({
            "Stock": item["Stock"],
            "Qty": item["Qty"],
            "Buy Price": item["Buy Price"],
            "Current Price": round(current_price,2),
            "Investment": round(investment,2),
            "Value": round(current_value,2),
            "P/L": round(profit,2),
            "P/L %": round(percent,2)
        })

    portfolio_df = pd.DataFrame(data_list)

    # =========================
    # METRICS
    # =========================
    profit_total = total_current - total_investment
    percent_total = (profit_total / total_investment) * 100 if total_investment != 0 else 0

    c1, c2, c3 = st.columns(3)

    c1.metric("💰 Total Investment", round(total_investment,2))
    c2.metric("📊 Current Value", round(total_current,2))
    c3.metric("📈 Total P/L", round(profit_total,2), f"{round(percent_total,2)}%")

    # =========================
    # TABLE
    # =========================
    st.dataframe(portfolio_df, use_container_width=True)

    # =========================
    # SMART SUMMARY
    # =========================
    st.subheader("🧠 Portfolio Insight")

    if percent_total > 10:
        st.success("🚀 Strong Portfolio Performance")
    elif percent_total > 0:
        st.info("📈 Moderate Gains")
    else:
        st.warning("⚠️ Portfolio in Loss")

else:
    st.info("No stocks added yet")