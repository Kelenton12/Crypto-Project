
import sqlite3

with open("schema.sql") as f:
    schema=f.read()

conn=sqlite3.connect("market.db")
conn.executescript(schema)
conn.close()

print("Database Created")
