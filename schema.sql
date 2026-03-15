
CREATE TABLE IF NOT EXISTS cryptocurrencies (
    id TEXT PRIMARY KEY,
    symbol TEXT,
    name TEXT,
    current_price REAL,
    market_cap INTEGER,
    market_cap_rank INTEGER,
    total_volume INTEGER,
    circulating_supply REAL,
    total_supply REAL,
    ath REAL,
    atl REAL,
    date DATE
);

CREATE TABLE IF NOT EXISTS crypto_prices (
    coin_id TEXT,
    date DATE,
    price_usd REAL
);

CREATE TABLE IF NOT EXISTS oil_prices (
    date DATE PRIMARY KEY,
    price_usd REAL
);

CREATE TABLE IF NOT EXISTS stock_prices (
    date DATE,
    open REAL,
    high REAL,
    low REAL,
    close REAL,
    volume INTEGER,
    ticker TEXT
);
