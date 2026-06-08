import yfinance as yf
import pandas as pd
import os

os.makedirs("data", exist_ok=True)

stocks = ['RELIANCE.NS','TCS.NS','HDFCBANK.NS','INFY.NS','HINDUNILVR.NS']

for stock in stocks:
    df = yf.download(
        stock,
        start="2021-01-01",
        auto_adjust=True,
        multi_level_index=False
    )

    df.reset_index(inplace=True)
    df["Stock"] = stock

    df.to_csv(f"data/{stock}.csv", index=False)

print("Download Complete")