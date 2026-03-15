
import requests
import pandas as pd
import sqlite3
import yfinance as yf

DB="market.db"

def get_crypto_metadata():
    url="https://api.coingecko.com/api/v3/coins/markets"
    params={
        "vs_currency":"usd",
        "order":"market_cap_desc",
        "per_page":250,
        "page":1,
        "sparkline":False
    }
    r=requests.get(url,params=params).json()
    df=pd.DataFrame(r)
    df=df[[
        "id","symbol","name","current_price","market_cap",
        "market_cap_rank","total_volume","circulating_supply",
        "total_supply","ath","atl","last_updated"
    ]]
    df["date"]=pd.to_datetime(df["last_updated"]).dt.date
    df=df.drop(columns=["last_updated"])
    return df

def get_crypto_prices(coin):
    url=f"https://api.coingecko.com/api/v3/coins/{coin}/market_chart"
    params={"vs_currency":"usd","days":365}
    r=requests.get(url,params=params).json()
    prices=r["prices"]
    df=pd.DataFrame(prices,columns=["ts","price_usd"])
    df["date"]=pd.to_datetime(df["ts"],unit="ms").dt.date
    df["coin_id"]=coin
    return df[["coin_id","date","price_usd"]]

def get_oil_prices():
    url="https://raw.githubusercontent.com/datasets/oil-prices/main/data/wti-daily.csv"
    df=pd.read_csv(url)
    df["date"]=pd.to_datetime(df["Date"]).dt.date
    df=df.rename(columns={"Price":"price_usd"})
    return df[["date","price_usd"]]

def get_stock_prices(ticker):
    data=yf.download(ticker,start="2020-01-01")
    data=data.reset_index()
    # Flatten multi-level columns if they exist
    if isinstance(data.columns, pd.MultiIndex):
        data.columns=['_'.join(col).strip() for col in data.columns.values]
    # Find the date column (could be 'Date', 'date', 'Date_', etc.)
    date_col = [col for col in data.columns if 'date' in col.lower()][0]
    data["ticker"]=ticker
    data["date"]=pd.to_datetime(data[date_col]).dt.date
    # Map column names, handling both original and flattened names
    rename_map = {}
    for col in data.columns:
        col_lower = col.lower()
        if 'open' in col_lower:
            rename_map[col] = 'open'
        elif 'high' in col_lower:
            rename_map[col] = 'high'
        elif 'low' in col_lower:
            rename_map[col] = 'low'
        elif 'close' in col_lower:
            rename_map[col] = 'close'
        elif 'volume' in col_lower:
            rename_map[col] = 'volume'
    data=data.rename(columns=rename_map)
    return data[["date","open","high","low","close","volume","ticker"]]

def load_all():
    conn=sqlite3.connect(DB)

    crypto=get_crypto_metadata()
    crypto.to_sql("cryptocurrencies",conn,if_exists="replace",index=False)

    top3=crypto.sort_values("market_cap_rank").head(3)["id"].tolist()

    for coin in top3:
        df=get_crypto_prices(coin)
        df.to_sql("crypto_prices",conn,if_exists="append",index=False)

    oil=get_oil_prices()
    oil.to_sql("oil_prices",conn,if_exists="replace",index=False)

    for t in ["^GSPC","^IXIC","^NSEI"]:
        stock=get_stock_prices(t)
        stock.to_sql("stock_prices",conn,if_exists="append",index=False)

    conn.close()
    print("Data Loaded")

if __name__=="__main__":
    load_all()
