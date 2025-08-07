import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(page_title="Stock Dashboard", layout="wide")

st.title("📈 Real-Time Stock Price Dashboard")

conn = sqlite3.connect("stock_prices.db", check_same_thread=False)
df = pd.read_sql("SELECT * FROM stock_data ORDER BY timestamp DESC", conn)

if df.empty:
    st.warning("No data found. Run stock_collector.py first.")
else:
    ticker = st.selectbox("Select Ticker", df["ticker"].unique())
    filtered = df[df["ticker"] == ticker]

    st.subheader(f"💹 Price Trend for {ticker}")
    st.line_chart(filtered.set_index("timestamp")[["price"]])

    st.subheader(f"📊 Volume Trend for {ticker}")
    st.bar_chart(filtered.set_index("timestamp")[["volume"]])

    st.subheader("🔍 Raw Data")
    st.dataframe(filtered)

conn.close()
