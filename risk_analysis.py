import pandas as pd
import pyodbc

conn = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost\\SQLEXPRESS01;"
    "DATABASE=FinanceAnalytics;"
    "Trusted_Connection=yes;"
)

df = pd.read_sql(
    "SELECT * FROM StockPrices",
    conn
)

results = []

for stock in df["StockName"].unique():

    temp = df[df["StockName"] == stock].copy()

    temp["DailyReturn"] = (
        temp["ClosePrice"].pct_change()*100
    )

    avg_return = temp["DailyReturn"].mean()

    volatility = temp["DailyReturn"].std()

    results.append([
        stock,
        round(avg_return,2),
        round(volatility,2)
    ])

summary = pd.DataFrame(
    results,
    columns=[
        "StockName",
        "AverageReturn",
        "Volatility"
    ]
)

print(summary)

cursor = conn.cursor()

for _, row in summary.iterrows():

    cursor.execute("""
    INSERT INTO StockRiskMetrics
    VALUES (?,?,?)
    """,
    row["StockName"],
    row["AverageReturn"],
    row["Volatility"]
    )

conn.commit()

cursor.close()
conn.close()

print("Risk Metrics Imported")