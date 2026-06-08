import pandas as pd
import pyodbc
import os

conn = pyodbc.connect(
    r"DRIVER={SQL Server};"
    r"SERVER=localhost\SQLEXPRESS01;"
    r"DATABASE=FinanceAnalytics;"
    r"Trusted_Connection=yes;"
)

cursor = conn.cursor()

files = [
    "RELIANCE.NS.csv",
    "TCS.NS.csv",
    "INFY.NS.csv",
    "HDFCBANK.NS.csv",
    "HINDUNILVR.NS.csv"
]

for file in files:

    df = pd.read_csv(f"data/{file}")

    for _, row in df.iterrows():

        cursor.execute("""
        INSERT INTO stockprices
        (TradeDate, OpenPrice, HighPrice, LowPrice,
         ClosePrice, Volume, StockName)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,

        row["Date"],
        row["Open"],
        row["High"],
        row["Low"],
        row["Close"],
        int(row["Volume"]),
        row["Stock"])

    print(f"{file} Imported")

conn.commit()
cursor.close()
conn.close()

print("All Stocks Imported Successfully")