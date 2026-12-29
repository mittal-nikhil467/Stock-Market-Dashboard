
import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Stock Dashboard", layout="wide")

st.title("Real-Time Stock Market Dashboard")

st.write("Analyze historical stock market data.")

stocks = {
    "Reliance": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS"
}

selected_company = st.selectbox(
    "Select Company",
    list(stocks.keys())
)

symbol = stocks[selected_company]

data = yf.Ticker(symbol).history(period="3mo")

if not data.empty:

    latest_price = data["Close"].iloc[-1]

    highest_price = data["High"].max()

    lowest_price = data["Low"].min()

    col1, col2, col3 = st.columns(3)

    col1.metric("Latest Price", f"₹{latest_price:.2f}")

    col2.metric("Highest Price", f"₹{highest_price:.2f}")

    col3.metric("Lowest Price", f"₹{lowest_price:.2f}")

    fig = px.line(
        data,
        x=data.index,
        y="Close",
        title=f"{selected_company} Stock Price"
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.error("Stock data not available.")
