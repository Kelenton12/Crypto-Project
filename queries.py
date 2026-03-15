
queries={
"Top 3 Cryptos by Market Cap":
"""SELECT name,market_cap FROM cryptocurrencies
ORDER BY market_cap DESC LIMIT 3""",

"Coins Near ATH":
"""SELECT name,current_price,ath
FROM cryptocurrencies
WHERE current_price >= ath*0.9""",

"Highest Bitcoin Price":
"""SELECT MAX(price_usd) FROM crypto_prices
WHERE coin_id='bitcoin'""",

"Highest Oil Price":
"""SELECT MAX(price_usd) FROM oil_prices""",

"NASDAQ Highest Close":
"""SELECT MAX(close) FROM stock_prices
WHERE ticker='^IXIC'"""
}
