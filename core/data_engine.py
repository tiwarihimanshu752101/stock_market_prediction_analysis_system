import yfinance as yf
import streamlit as st

def get_stock_data(symbol, period="1y"):
    try:
        df = yf.download(symbol, period=period, progress=False)

        if df is None or df.empty:
            st.error("No data found for this stock")
            return None

        return df.dropna()

    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return None