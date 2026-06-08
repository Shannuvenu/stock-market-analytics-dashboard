import pandas as pd
import pyodbc

# SQL Server Connection
conn = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost\\SQLEXPRESS01;"
    "DATABASE=FinanceAnalytics;"
    "Trusted_Connection=yes;"
)

# Read data from SQL
df = pd.read_sql(
    "SELECT * FROM StockPrices",
    conn
)

# Reliance Data
reliance = df[df["StockName"] == "RELIANCE.NS"].copy()

# Sort by date
reliance = reliance.sort_values("TradeDate")

# Daily Return %
reliance["DailyReturn"] = (
    reliance["ClosePrice"].pct_change() * 100
)

print(reliance["DailyReturn"].describe())

conn.close()
avg_return = reliance["DailyReturn"].mean()
volatility = reliance["DailyReturn"].std()

print("\n")
print(f"Average Return : {avg_return:.2f}%")
print(f"Volatility : {volatility:.2f}%")