# 📈 StockVision Pro — Stock Market Dashboard

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red?style=for-the-badge&logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-5.15+-purple?style=for-the-badge)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3+-orange?style=for-the-badge)
![yfinance](https://img.shields.io/badge/yfinance-0.2.28+-green?style=for-the-badge)

**A professional, interactive Stock Market Dashboard built with Python & Streamlit.**

</div>

---

## 👤 Intern Information

| Field         | Details              |
|---------------|----------------------|
| **Name**      | Angari Vaishnavi     |
| **Project**   | Stock Market Dashboard |
| **Duration**  | 8 Weeks              |
| **Tech Stack**| Python, Streamlit, Plotly, scikit-learn, yfinance |

---

## 📌 Project Scope

StockVision Pro is a comprehensive stock market analytics dashboard built for investors, analysts, and data science learners. It fetches real-time and historical stock data, visualizes trends using interactive charts, applies technical indicators, runs machine learning predictions, and manages a personal portfolio — all within a sleek dark-mode web interface.

---

## ✨ Features

### 🏠 Dashboard
- Real-time stock price display with live P&L
- Key metrics: Open, High, Low, Volume, 52W High/Low
- Interactive price chart with SMA overlays
- Statistical summary: returns, volatility, Sharpe ratio

### 📊 Stock Analysis
- **Candlestick Chart** — OHLC price action with volume
- **Moving Averages** — SMA (20, 50) + EMA (12, 26)
- **RSI** — Relative Strength Index with overbought/oversold zones
- **MACD** — Signal line + histogram
- **Bollinger Bands** — Volatility envelope
- Signal interpretation (Bullish/Bearish indicators)
- Downloadable raw historical data

### 🤖 ML Prediction
- **Models**: Linear Regression, Random Forest, SVR, Ridge Regression
- Feature engineering from 25+ technical indicators
- Configurable forecast window (7–90 days)
- Performance metrics: R², MAE, RMSE, MAPE
- Interactive actual vs. predicted vs. forecast chart
- Forecasted price table with dates

### 💼 Portfolio Manager
- Add/remove stocks with buy price and share quantity
- Live P&L calculation with current market prices
- Portfolio allocation donut chart
- Individual stock performance bar chart
- Weighted average cost tracking
- Persistent JSON storage

### 📰 Market News
- Latest news articles via Yahoo Finance
- Source, timestamp, and direct article links

### 📤 Export
- Download historical OHLCV + indicators as CSV
- Export summary statistics report as CSV
- Interactive charts downloadable as images

---

## 🛠️ Technologies Used

| Category        | Tools/Libraries                                |
|-----------------|------------------------------------------------|
| Language        | Python 3.10+                                  |
| Web Framework   | Streamlit 1.28+                               |
| Data Fetching   | yfinance (Yahoo Finance API)                  |
| Data Analysis   | Pandas, NumPy                                 |
| Visualization   | Plotly, Matplotlib, Seaborn                   |
| ML / AI         | scikit-learn (Linear, RF, SVR, Ridge)         |
| Styling         | Custom CSS (dark theme, Space Mono font)      |
| Storage         | JSON (portfolio), Streamlit session state     |

---

## 📁 Project Structure

```
stock-market-dashboard/
│
├── app.py                    ← Main Streamlit application
├── requirements.txt          ← Python dependencies
├── README.md                 ← This file
│
├── utils/
│   ├── __init__.py
│   ├── data_fetcher.py       ← Yahoo Finance API calls
│   ├── indicators.py         ← Technical indicators (SMA, RSI, MACD…)
│   ├── ml_model.py           ← ML model training & prediction
│   ├── portfolio.py          ← Portfolio CRUD operations
│   └── helpers.py            ← Formatting helpers
│
├── components/
│   ├── __init__.py
│   └── charts.py             ← All Plotly chart functions
│
├── data/
│   └── portfolio.json        ← Portfolio storage (auto-created)
│
├── models/                   ← (Optional) saved model artifacts
├── assets/                   ← Images, icons
├── screenshots/              ← Dashboard screenshots
├── notebooks/                ← Jupyter notebooks for exploration
│
└── docs/
    └── report.md             ← Project documentation report
```

---

## ⚙️ Installation Guide

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)
- Internet connection (for live data)

### Step 1 — Clone the Repository
```bash
git clone https://github.com/your-username/stock-market-dashboard.git
cd stock-market-dashboard
```

### Step 2 — Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate
```

### Step 3 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the Dashboard
```bash
streamlit run app.py
```

The app will open automatically at `http://localhost:8501`

---

## 🚀 How to Run

1. Open terminal and navigate to the project folder
2. Activate your virtual environment
3. Run: `streamlit run app.py`
4. In the sidebar: enter a ticker symbol (e.g., `AAPL`, `TSLA`)
5. Select date range and interval
6. Navigate using the sidebar menu

### Supported Ticker Symbols
```
US Stocks:    AAPL, MSFT, GOOGL, AMZN, TSLA, META, NVDA, NFLX
ETFs:         SPY, QQQ, VOO, IWM
Crypto:       BTC-USD, ETH-USD, DOGE-USD
Forex:        EURUSD=X, GBPUSD=X
Indices:      ^GSPC (S&P 500), ^DJI (Dow), ^IXIC (NASDAQ)
```

---

## 📐 Technical Indicators — Explained

| Indicator | Formula | Signal |
|-----------|---------|--------|
| **SMA** | Average of last N closes | Price > SMA → Bullish |
| **EMA** | Weighted average (recent prices emphasized) | EMA12 > EMA26 → Bullish |
| **RSI** | Avg Gain / Avg Loss × 100 | > 70 Overbought, < 30 Oversold |
| **MACD** | EMA(12) − EMA(26) | Crosses Signal → Trade signal |
| **Bollinger Bands** | SMA ± 2×StdDev | Band touch → Reversal signal |

---

## 🤖 ML Models

| Model | Strength | Best For |
|-------|----------|----------|
| Linear Regression | Simple, fast | Linear trends |
| Random Forest | Non-linear, robust | Complex patterns |
| SVR | Handles outliers | Noisy data |
| Ridge Regression | Regularized | Prevents overfitting |

**Feature Set (25+ features):**
SMA-5/10/20/50, EMA-12/26, RSI, MACD, Signal, Bollinger Bands, Daily Return, Volume Ratio, Volatility, Lag Features (1–7 days)

---

## 🔮 Future Improvements

- [ ] LSTM deep learning model for sequential prediction
- [ ] Real-time WebSocket price updates
- [ ] AI chatbot for natural language stock queries
- [ ] News sentiment analysis (NLP)
- [ ] Cryptocurrency support with DeFi data
- [ ] Multi-stock comparison tool
- [ ] Sector-wise heatmaps
- [ ] Portfolio optimization (Markowitz, Sharpe)
- [ ] Alert system (email/SMS on price thresholds)
- [ ] Paper trading simulation mode

---

## 📤 GitHub Upload Steps

```bash
# 1. Initialize repository
git init

# 2. Add all files
git add .

# 3. Commit
git commit -m "feat: Initial release - StockVision Pro Dashboard"

# 4. Create GitHub repo at github.com/new

# 5. Add remote
git remote add origin https://github.com/YOUR_USERNAME/stock-market-dashboard.git

# 6. Push
git branch -M main
git push -u origin main
```

---

## ⚠️ Disclaimer

> This dashboard is for **educational and research purposes only**.
> The ML predictions and technical indicators shown are **not financial advice**.
> Always consult a qualified financial advisor before making investment decisions.
> Past performance does not guarantee future results.

---

## 📄 License

MIT License — free to use, modify, and distribute with attribution.

---

<div align="center">
Made with ❤️ by <strong>Angari Vaishnavi</strong> | StockVision Pro v1.0
</div>
