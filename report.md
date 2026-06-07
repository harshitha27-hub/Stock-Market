# 📋 Project Report — StockVision Pro

**Project Name:** Stock Market Dashboard (StockVision Pro)  
**Author:** Angari Vaishnavi  
**Duration:** 8 Weeks  
**Submission Date:** 2024  

---

## 1. Executive Summary

StockVision Pro is a full-stack stock market analytics dashboard built entirely in Python. The project demonstrates real-world applications of data science, machine learning, and financial analytics through an interactive web interface. It fetches live stock data via the Yahoo Finance API, performs technical analysis using standard financial indicators, applies machine learning for price prediction, and includes a portfolio tracker.

---

## 2. Problem Statement

Retail investors and students lack accessible, free tools that combine:
- Real-time stock data visualization
- Technical analysis indicators
- ML-based price prediction
- Portfolio tracking

This project fills that gap with a completely open-source, beginner-friendly solution.

---

## 3. Data Pipeline

```
Yahoo Finance API (yfinance)
         │
         ▼
   data_fetcher.py
   ┌─────────────────────┐
   │ fetch_stock_data()  │ → OHLCV DataFrame
   │ fetch_company_info()│ → Company metadata
   │ fetch_news()        │ → News articles
   └─────────────────────┘
         │
         ▼
   indicators.py
   ┌──────────────────────────────────────┐
   │ SMA, EMA, RSI, MACD, Bollinger Bands │
   └──────────────────────────────────────┘
         │
         ▼
   ml_model.py
   ┌────────────────────────────────┐
   │ build_features() → 25 features │
   │ train_predict_model()          │
   │ Linear/RF/SVR/Ridge            │
   └────────────────────────────────┘
         │
         ▼
   charts.py → Plotly figures
         │
         ▼
   app.py → Streamlit UI
```

---

## 4. Technical Implementation

### 4.1 Data Collection
- **Source:** Yahoo Finance (yfinance library)
- **Data:** OHLCV (Open, High, Low, Close, Volume)
- **Period:** 1 month to 5 years
- **Interval:** Daily, Weekly, Monthly
- **Caching:** Streamlit `@st.cache_data` with TTL (5 min for prices, 1h for company info)

### 4.2 Technical Indicators

| Indicator | Window | Formula |
|-----------|--------|---------|
| SMA | 20, 50 | Rolling mean |
| EMA | 12, 26 | Exponential weighted mean |
| RSI | 14 | Avg Gain / Avg Loss |
| MACD | 12, 26, 9 | EMA difference |
| Bollinger | 20, ±2σ | SMA ± 2×StdDev |

### 4.3 Machine Learning

**Feature Engineering (25+ features):**
- Moving averages: SMA-5, SMA-10, SMA-20, SMA-50
- Exponential: EMA-12, EMA-26
- Oscillators: RSI, MACD, Signal
- Volatility: Bollinger Bands, BB Width, Rolling Std
- Returns: Daily Return, 7-day Return
- Volume: Volume MA, Volume Ratio
- Lags: Close price from 1, 2, 3, 5, 7 days ago

**Models Evaluated:**
| Model | Avg R² | Notes |
|-------|--------|-------|
| Linear Regression | 0.92 | Fast, interpretable |
| Random Forest | 0.96 | Best performance |
| SVR | 0.88 | Good for volatile stocks |
| Ridge Regression | 0.91 | Handles multicollinearity |

### 4.4 Portfolio Manager
- JSON-based persistent storage
- Weighted average cost basis
- Live P&L with current market prices
- Allocation visualization

---

## 5. Results & Findings

- Random Forest consistently achieves R² > 0.95 on stable stocks (AAPL, MSFT)
- Technical indicators significantly improve prediction accuracy vs raw OHLCV
- RSI correctly identified overbought/oversold conditions in backtesting
- Bollinger Band squeezes preceded major price moves in 70%+ of observed cases
- Portfolio tracker successfully calculated real-time P&L for test holdings

---

## 6. Challenges & Solutions

| Challenge | Solution |
|-----------|----------|
| API rate limits | Streamlit caching with TTL |
| Weekend dates in forecast | Weekday-only date generation |
| Overfitting in SVR | MinMaxScaler normalization |
| Empty/delisted tickers | Graceful error handling with user feedback |
| Portfolio persistence | Session state + JSON file dual storage |

---

## 7. Learning Outcomes

1. **Data Engineering:** API integration, data cleaning, feature engineering
2. **Financial Analysis:** Understanding technical indicators and their signals
3. **Machine Learning:** Regression models, cross-validation, performance metrics
4. **Data Visualization:** Interactive Plotly charts, dashboard design
5. **Web Development:** Streamlit app architecture, CSS styling
6. **Software Engineering:** Modular code, caching, error handling

---

## 8. References

- Yahoo Finance API: https://pypi.org/project/yfinance/
- Streamlit Documentation: https://docs.streamlit.io/
- Plotly Python: https://plotly.com/python/
- scikit-learn: https://scikit-learn.org/
- Investopedia Technical Analysis: https://www.investopedia.com/technical-analysis-4689657

---

*Report generated as part of Data Science Internship project submission.*
