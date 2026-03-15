
import streamlit as st
import pandas as pd
import sqlite3
from queries import queries

DB="market.db"

conn=sqlite3.connect(DB)

st.title("Cross Market Analysis Dashboard")

page=st.sidebar.selectbox(
"Navigation",
["Market Snapshot","SQL Query Runner","Top Crypto Analysis"]
)

if page=="Market Snapshot":
    st.header("Market Snapshot")

    btc=pd.read_sql("SELECT AVG(price_usd) as avg_price FROM crypto_prices WHERE coin_id='bitcoin'",conn)
    oil=pd.read_sql("SELECT AVG(price_usd) as avg_price FROM oil_prices",conn)
    sp=pd.read_sql("SELECT AVG(close) as avg_price FROM stock_prices WHERE ticker='^GSPC'",conn)
    nifty=pd.read_sql("SELECT AVG(close) as avg_price FROM stock_prices WHERE ticker='^NSEI'",conn)

    st.metric("Bitcoin Avg Price",round(btc.iloc[0,0],2))
    st.metric("Oil Avg Price",round(oil.iloc[0,0],2))
    st.metric("S&P500 Avg Close",round(sp.iloc[0,0],2))
    st.metric("NIFTY Avg Close",round(nifty.iloc[0,0],2))

    df=pd.read_sql("""
    SELECT c.date,
    c.price_usd bitcoin,
    o.price_usd oil
    FROM crypto_prices c
    JOIN oil_prices o ON c.date=o.date
    WHERE coin_id='bitcoin'
    LIMIT 100
    """,conn)

    st.dataframe(df)


elif page=="SQL Query Runner":
    st.header("Run SQL Queries")

    q=st.selectbox("Choose Query",list(queries.keys()))
    if st.button("Run Query"):
        df=pd.read_sql(queries[q],conn)
        st.dataframe(df)


elif page=="Top Crypto Analysis":

    st.header("Crypto Trend")

    coins=pd.read_sql("SELECT DISTINCT coin_id FROM crypto_prices",conn)
    coin=st.selectbox("Select Coin",coins["coin_id"])

    df=pd.read_sql(f"SELECT date,price_usd FROM crypto_prices WHERE coin_id='{coin}'",conn)

    st.line_chart(df.set_index("date"))
    st.dataframe(df)
