# 📈 Stock Market Analytics Dashboard

An end-to-end Stock Market Analytics Project built using Python, SQL Server, and Power BI.

This project collects stock market data, stores it in SQL Server, performs return and risk analysis using Python, and visualizes insights through interactive Power BI dashboards.

---

## 🚀 Project Overview

The goal of this project is to analyze stock market performance and risk metrics for selected NSE stocks.

The project covers:

- Data Collection using Python
- Data Storage in SQL Server
- Return Analysis
- Volatility (Risk) Analysis
- Interactive Power BI Dashboard
- Stock Performance Visualization

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- SQL Server
- PyODBC
- SQLAlchemy
- Power BI
- Yahoo Finance API (yFinance)

---

## 📂 Project Structure

```text
Finance_Analytics_Project/

│
├── data/
│
├── download_data.py
├── import_to_sql.py
├── returns_analysis.py
├── risk_analysis.py
│
├── requirements.txt
├── finance_analytics.pbix
│
├── screenshots/
│   ├── dashboard_page1.png
│   └── dashboard_page2.png
│
└── README.md
```

---

## 🔄 Workflow

### Step 1 – Data Collection

Historical stock market data was downloaded using Yahoo Finance.

Stocks analyzed:

- HDFCBANK.NS
- RELIANCE.NS
- INFY.NS
- TCS.NS
- HINDUNILVR.NS

---

### Step 2 – Data Storage

Downloaded data was stored in SQL Server database.

Database:

```sql
FinanceAnalytics
```

Table:

```sql
StockPrices
```

---

### Step 3 – Return Analysis

Daily returns were calculated using:

```python
Daily Return = Percentage Change in Close Price
```

Metrics calculated:

- Average Return
- Daily Return Statistics

---

### Step 4 – Risk Analysis

Volatility was calculated using standard deviation of daily returns.

Metrics calculated:

- Average Return
- Volatility
- Highest Return
- Lowest Risk

Results stored in:

```sql
StockRiskMetrics
```

---

## 📊 Dashboard Features

### Page 1 – Stock Market Overview

- Total Records
- Total Stocks
- Highest Close Price
- Average Close Price
- Average Volume Analysis
- Average Close Price Analysis
- Stock Price Trend (2021–2026)
- Date Filter
- Stock Filter

### Page 2 – Risk & Return Analysis

- Average Return
- Highest Return
- Lowest Risk
- Risk vs Return Scatter Plot
- Return Comparison
- Volatility Comparison

---

## 📈 Key Insights

### Highest Average Return

RELIANCE.NS

### Lowest Risk

HINDUNILVR.NS

### Highest Volatility

INFY.NS

### Highest Trading Volume

HDFCBANK.NS

---

## 📷 Dashboard Screenshots

### Dashboard Page 1

![Dashboard Page 1](screenshots/dashboard_page1.png)

### Dashboard Page 2

![Dashboard Page 2](screenshots/dashboard_page2.png)

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Stock-Market-Analytics-Dashboard.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run scripts:

```bash
python download_data.py

python import_to_sql.py

python returns_analysis.py

python risk_analysis.py
```

---

## 🎯 Future Improvements

- More NSE Stocks
- Real-Time Stock Data
- Portfolio Optimization
- Sharpe Ratio Analysis
- Sector-wise Analysis
- Automated Dashboard Refresh

---

## 👨‍💻 Author

Venugopal K

BCA Graduate | Data Analytics Enthusiast

Skills:
Python • SQL Server • Power BI • Excel • Data Analytics

---

⭐ If you found this project useful, feel free to star the repository.