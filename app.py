"""
╔══════════════════════════════════════════════════════════════╗
║         STOCK MARKET DASHBOARD - Main Application            ║
║         Internship Project | Python + Streamlit              ║
╚══════════════════════════════════════════════════════════════╝

Author: Angari Vaishnavi
Project: Stock Market Dashboard
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# ─── Page Config ───────────────────────────────────────────────
st.set_page_config(
    page_title="StockVision Pro",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── Import Custom Modules ──────────────────────────────────────
from utils.data_fetcher import fetch_stock_data, fetch_company_info, fetch_news
from utils.indicators import (
    calculate_sma, calculate_ema, calculate_rsi,
    calculate_macd, calculate_bollinger_bands
)
from utils.ml_model import train_predict_model
from utils.portfolio import (
    load_portfolio, save_portfolio,
    add_stock_to_portfolio, remove_stock_from_portfolio,
    calculate_portfolio_metrics
)
from utils.helpers import format_currency, format_percentage, get_color
from components.charts import (
    plot_candlestick, plot_volume, plot_moving_averages,
    plot_daily_returns, plot_rsi, plot_macd, plot_bollinger,
    plot_prediction, plot_portfolio_pie, plot_portfolio_performance
)

# ─── Custom CSS ─────────────────────────────────────────────────
def load_css():
    st.markdown("""
    <style>
    /* ── Global & Font ── */
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    /* ── Dark Background ── */
    .stApp {
        background: linear-gradient(135deg, #0a0e1a 0%, #0d1224 50%, #0a0e1a 100%);
        color: #e2e8f0;
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1224 0%, #111827 100%);
        border-right: 1px solid #1e293b;
    }
    [data-testid="stSidebar"] * { color: #e2e8f0 !important; }

    /* ── Metric Cards ── */
    .metric-card {
        background: linear-gradient(135deg, #111827 0%, #1a2235 100%);
        border: 1px solid #1e293b;
        border-radius: 16px;
        padding: 20px 24px;
        margin: 8px 0;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 2px;
        background: linear-gradient(90deg, #6366f1, #8b5cf6, #a78bfa);
    }
    .metric-card:hover {
        transform: translateY(-2px);
        border-color: #6366f1;
        box-shadow: 0 8px 32px rgba(99, 102, 241, 0.15);
    }
    .metric-label {
        font-size: 12px;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        font-weight: 600;
    }
    .metric-value {
        font-family: 'Space Mono', monospace;
        font-size: 26px;
        font-weight: 700;
        color: #f1f5f9;
        margin: 4px 0;
    }
    .metric-delta {
        font-size: 13px;
        font-weight: 600;
    }
    .positive { color: #10b981; }
    .negative { color: #ef4444; }

    /* ── Section Headers ── */
    .section-header {
        font-family: 'Space Mono', monospace;
        font-size: 14px;
        font-weight: 700;
        letter-spacing: 3px;
        text-transform: uppercase;
        color: #6366f1;
        padding: 8px 0;
        border-bottom: 1px solid #1e293b;
        margin-bottom: 16px;
    }

    /* ── News Cards ── */
    .news-card {
        background: #111827;
        border: 1px solid #1e293b;
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
        transition: border-color 0.2s;
    }
    .news-card:hover { border-color: #6366f1; }
    .news-title {
        font-size: 15px;
        font-weight: 600;
        color: #f1f5f9;
        margin-bottom: 6px;
    }
    .news-meta {
        font-size: 12px;
        color: #64748b;
    }
    .news-link a {
        color: #6366f1;
        text-decoration: none;
        font-size: 13px;
        font-weight: 600;
    }

    /* ── Logo / Brand ── */
    .brand-logo {
        font-family: 'Space Mono', monospace;
        font-size: 22px;
        font-weight: 700;
        background: linear-gradient(90deg, #6366f1, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 2px;
    }

    /* ── Ticker Tape ── */
    .ticker-banner {
        background: #111827;
        border: 1px solid #1e293b;
        border-radius: 8px;
        padding: 10px 16px;
        font-family: 'Space Mono', monospace;
        font-size: 13px;
        color: #94a3b8;
        margin-bottom: 20px;
    }

    /* ── Portfolio Table ── */
    .portfolio-table { width: 100%; border-collapse: collapse; }
    .portfolio-table th {
        background: #1e293b;
        color: #94a3b8;
        font-size: 11px;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        padding: 12px;
        text-align: left;
    }
    .portfolio-table td {
        padding: 12px;
        border-bottom: 1px solid #1e293b;
        color: #e2e8f0;
        font-size: 14px;
    }

    /* ── Buttons ── */
    .stButton button {
        background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        padding: 10px 20px !important;
        transition: all 0.2s !important;
    }
    .stButton button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 16px rgba(99, 102, 241, 0.4) !important;
    }

    /* ── Inputs ── */
    .stTextInput input, .stSelectbox select, .stNumberInput input {
        background: #111827 !important;
        border: 1px solid #1e293b !important;
        color: #e2e8f0 !important;
        border-radius: 8px !important;
    }

    /* ── Tabs ── */
    .stTabs [data-baseweb="tab"] {
        background: transparent !important;
        color: #64748b !important;
        font-weight: 600;
        font-size: 14px;
        padding: 10px 16px;
    }
    .stTabs [aria-selected="true"] {
        color: #6366f1 !important;
        border-bottom: 2px solid #6366f1 !important;
    }

    /* ── Hide Streamlit Branding ── */
    #MainMenu, footer, header { visibility: hidden; }
    </style>
    """, unsafe_allow_html=True)


# ─── Sidebar ────────────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        st.markdown('<div class="brand-logo">📈 StockVision</div>', unsafe_allow_html=True)
        st.markdown('<div style="color:#64748b;font-size:12px;margin-bottom:24px;">PRO DASHBOARD</div>', unsafe_allow_html=True)

        st.markdown("---")

        # Navigation
        page = st.radio(
            "Navigation",
            ["🏠 Dashboard", "📊 Stock Analysis", "🤖 ML Prediction",
             "💼 Portfolio", "📰 Market News", "📤 Export Data"],
            label_visibility="collapsed"
        )

        st.markdown("---")

        # Stock Search
        st.markdown('<div class="section-header">SEARCH STOCK</div>', unsafe_allow_html=True)
        ticker = st.text_input("Ticker Symbol", value="AAPL", placeholder="e.g. AAPL, TSLA").upper().strip()

        # Date Range
        st.markdown('<div class="section-header">DATE RANGE</div>', unsafe_allow_html=True)
        period = st.selectbox("Period", ["1mo", "3mo", "6mo", "1y", "2y", "5y"], index=3)

        # Interval
        interval = st.selectbox("Interval", ["1d", "1wk", "1mo"], index=0)

        st.markdown("---")
        st.markdown("""
        <div style='color:#475569;font-size:11px;text-align:center;'>
        Data via Yahoo Finance API<br>
        StockVision Pro v1.0<br>
        © 2024 Angari Vaishnavi
        </div>
        """, unsafe_allow_html=True)

    return page, ticker, period, interval


# ─── Dashboard Page ─────────────────────────────────────────────
def render_dashboard(ticker, period, interval):
    st.markdown("## 🏠 Market Dashboard")

    # Fetch data
    with st.spinner(f"Fetching data for {ticker}..."):
        df, error = fetch_stock_data(ticker, period, interval)

    if error or df is None or df.empty:
        st.error(f"❌ Could not fetch data for **{ticker}**. Please check the ticker symbol.")
        st.info("💡 Try: AAPL, MSFT, GOOGL, AMZN, TSLA, NFLX, META, NVDA")
        return

    info = fetch_company_info(ticker)
    current_price = df['Close'].iloc[-1]
    prev_price = df['Close'].iloc[-2] if len(df) > 1 else current_price
    price_change = current_price - prev_price
    price_pct = (price_change / prev_price) * 100

    # Company header
    col_info, col_badge = st.columns([3, 1])
    with col_info:
        company_name = info.get('longName', ticker) if info else ticker
        sector = info.get('sector', 'N/A') if info else 'N/A'
        industry = info.get('industry', 'N/A') if info else 'N/A'
        st.markdown(f"""
        <h2 style='margin:0;color:#f1f5f9'>{company_name}
            <span style='font-size:16px;color:#64748b;font-weight:400;'> ({ticker})</span>
        </h2>
        <div style='color:#64748b;font-size:14px'>{sector} · {industry}</div>
        """, unsafe_allow_html=True)
    with col_badge:
        color = "#10b981" if price_change >= 0 else "#ef4444"
        arrow = "▲" if price_change >= 0 else "▼"
        st.markdown(f"""
        <div style='text-align:right;padding-top:8px'>
            <div style='font-family:Space Mono,monospace;font-size:28px;font-weight:700;color:{color}'>
                ${current_price:.2f}
            </div>
            <div style='color:{color};font-size:14px;font-weight:600'>
                {arrow} ${abs(price_change):.2f} ({abs(price_pct):.2f}%)
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Key Metrics Row
    col1, col2, col3, col4, col5, col6 = st.columns(6)
    metrics = [
        ("Open", f"${df['Open'].iloc[-1]:.2f}", None),
        ("High", f"${df['High'].iloc[-1]:.2f}", None),
        ("Low", f"${df['Low'].iloc[-1]:.2f}", None),
        ("Volume", f"{df['Volume'].iloc[-1]:,.0f}", None),
        ("52W High", f"${df['High'].max():.2f}", None),
        ("52W Low", f"${df['Low'].min():.2f}", None),
    ]
    for col, (label, val, delta) in zip([col1, col2, col3, col4, col5, col6], metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value" style="font-size:18px">{val}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Main Chart
    st.markdown('<div class="section-header">PRICE OVERVIEW</div>', unsafe_allow_html=True)

    # Add SMA for the overview
    df['SMA_20'] = calculate_sma(df['Close'], 20)
    df['SMA_50'] = calculate_sma(df['Close'], 50)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df.index, y=df['Close'],
        name='Close Price',
        line=dict(color='#6366f1', width=2),
        fill='tonexty',
        fillcolor='rgba(99,102,241,0.05)'
    ))
    fig.add_trace(go.Scatter(x=df.index, y=df['SMA_20'], name='SMA 20',
                             line=dict(color='#f59e0b', width=1.5, dash='dot')))
    fig.add_trace(go.Scatter(x=df.index, y=df['SMA_50'], name='SMA 50',
                             line=dict(color='#10b981', width=1.5, dash='dot')))

    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=400,
        legend=dict(orientation='h', yanchor='bottom', y=1.02),
        xaxis=dict(gridcolor='#1e293b', showgrid=True),
        yaxis=dict(gridcolor='#1e293b', showgrid=True, tickprefix='$'),
        margin=dict(l=0, r=0, t=40, b=0),
        hovermode='x unified'
    )
    st.plotly_chart(fig, use_container_width=True)

    # Volume + Daily Returns side by side
    col_vol, col_ret = st.columns(2)
    with col_vol:
        st.plotly_chart(plot_volume(df), use_container_width=True)
    with col_ret:
        st.plotly_chart(plot_daily_returns(df), use_container_width=True)

    # Stats Summary
    st.markdown('<div class="section-header">STATISTICAL SUMMARY</div>', unsafe_allow_html=True)
    col_s1, col_s2 = st.columns(2)
    with col_s1:
        stats = df['Close'].describe()
        stats_df = pd.DataFrame({
            'Metric': ['Count', 'Mean', 'Std Dev', 'Min', '25%', 'Median', '75%', 'Max'],
            'Value': [
                f"{stats['count']:.0f} days",
                f"${stats['mean']:.2f}",
                f"${stats['std']:.2f}",
                f"${stats['min']:.2f}",
                f"${stats['25%']:.2f}",
                f"${stats['50%']:.2f}",
                f"${stats['75%']:.2f}",
                f"${stats['max']:.2f}",
            ]
        })
        st.dataframe(stats_df, use_container_width=True, hide_index=True)
    with col_s2:
        daily_ret = df['Close'].pct_change().dropna()
        extra_stats = {
            'Metric': ['Total Return', 'Ann. Volatility', 'Best Day', 'Worst Day',
                       'Positive Days', 'Avg Daily Return', 'Sharpe Ratio (approx)'],
            'Value': [
                format_percentage((df['Close'].iloc[-1] / df['Close'].iloc[0] - 1) * 100),
                format_percentage(daily_ret.std() * np.sqrt(252) * 100),
                format_percentage(daily_ret.max() * 100),
                format_percentage(daily_ret.min() * 100),
                f"{(daily_ret > 0).sum()} / {len(daily_ret)} ({(daily_ret > 0).mean()*100:.1f}%)",
                format_percentage(daily_ret.mean() * 100),
                f"{(daily_ret.mean() / daily_ret.std() * np.sqrt(252)):.2f}",
            ]
        }
        st.dataframe(pd.DataFrame(extra_stats), use_container_width=True, hide_index=True)


# ─── Stock Analysis Page ─────────────────────────────────────────
def render_analysis(ticker, period, interval):
    st.markdown("## 📊 Technical Analysis")

    with st.spinner(f"Loading analysis for {ticker}..."):
        df, error = fetch_stock_data(ticker, period, interval)

    if error or df is None or df.empty:
        st.error(f"❌ Could not load data for {ticker}")
        return

    # Calculate all indicators
    df['SMA_20'] = calculate_sma(df['Close'], 20)
    df['SMA_50'] = calculate_sma(df['Close'], 50)
    df['EMA_12'] = calculate_ema(df['Close'], 12)
    df['EMA_26'] = calculate_ema(df['Close'], 26)
    df['RSI'] = calculate_rsi(df['Close'])
    df['MACD'], df['Signal'], df['Hist'] = calculate_macd(df['Close'])
    df['BB_Upper'], df['BB_Middle'], df['BB_Lower'] = calculate_bollinger_bands(df['Close'])

    tabs = st.tabs(["📉 Candlestick", "📈 Moving Averages", "📊 RSI",
                    "⚡ MACD", "🎯 Bollinger Bands", "📋 Raw Data"])

    with tabs[0]:
        st.plotly_chart(plot_candlestick(df, ticker), use_container_width=True)

    with tabs[1]:
        st.plotly_chart(plot_moving_averages(df, ticker), use_container_width=True)

        # Signal interpretation
        latest = df.dropna().iloc[-1]
        col1, col2, col3 = st.columns(3)
        with col1:
            signal_sma = "🟢 Bullish" if latest['Close'] > latest['SMA_50'] else "🔴 Bearish"
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">SMA Signal</div>
                <div style="font-size:18px;font-weight:700">{signal_sma}</div>
                <div style="color:#64748b;font-size:12px">Price vs SMA-50</div>
            </div>""", unsafe_allow_html=True)
        with col2:
            signal_ema = "🟢 Bullish" if latest['EMA_12'] > latest['EMA_26'] else "🔴 Bearish"
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">EMA Signal</div>
                <div style="font-size:18px;font-weight:700">{signal_ema}</div>
                <div style="color:#64748b;font-size:12px">EMA-12 vs EMA-26</div>
            </div>""", unsafe_allow_html=True)
        with col3:
            rsi_val = latest['RSI']
            rsi_signal = "🔴 Overbought" if rsi_val > 70 else ("🟢 Oversold" if rsi_val < 30 else "🟡 Neutral")
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">RSI Signal</div>
                <div style="font-size:18px;font-weight:700">{rsi_signal}</div>
                <div style="color:#64748b;font-size:12px">RSI = {rsi_val:.1f}</div>
            </div>""", unsafe_allow_html=True)

    with tabs[2]:
        st.plotly_chart(plot_rsi(df), use_container_width=True)
        st.info("""
        **RSI Interpretation:**
        - **RSI > 70** → Overbought (consider selling)
        - **RSI < 30** → Oversold (consider buying)
        - **RSI 30–70** → Neutral zone
        """)

    with tabs[3]:
        st.plotly_chart(plot_macd(df), use_container_width=True)
        st.info("""
        **MACD Interpretation:**
        - **MACD crosses above Signal** → Bullish momentum
        - **MACD crosses below Signal** → Bearish momentum
        - **Histogram positive** → Increasing bullish pressure
        """)

    with tabs[4]:
        st.plotly_chart(plot_bollinger(df, ticker), use_container_width=True)
        st.info("""
        **Bollinger Bands Interpretation:**
        - **Price touches upper band** → Potentially overbought
        - **Price touches lower band** → Potentially oversold
        - **Bands squeezing** → Low volatility, breakout expected
        """)

    with tabs[5]:
        st.markdown("### Historical Data")
        display_df = df[['Open', 'High', 'Low', 'Close', 'Volume']].copy()
        display_df.index = display_df.index.strftime('%Y-%m-%d')
        display_df = display_df.sort_index(ascending=False)
        display_df['Volume'] = display_df['Volume'].apply(lambda x: f"{x:,.0f}")
        for col in ['Open', 'High', 'Low', 'Close']:
            display_df[col] = display_df[col].apply(lambda x: f"${x:.2f}")
        st.dataframe(display_df, use_container_width=True)


# ─── ML Prediction Page ─────────────────────────────────────────
def render_prediction(ticker, period, interval):
    st.markdown("## 🤖 ML Price Prediction")

    with st.spinner(f"Preparing ML model for {ticker}..."):
        df, error = fetch_stock_data(ticker, "5y", "1d")

    if error or df is None or df.empty:
        st.error(f"❌ Insufficient data for {ticker}")
        return

    col1, col2 = st.columns([2, 1])
    with col2:
        model_type = st.selectbox("Model", ["Linear Regression", "Random Forest", "SVR", "Ridge Regression"])
        forecast_days = st.slider("Forecast Days", 7, 90, 30)
        test_size = st.slider("Test Split %", 10, 40, 20)
        train_btn = st.button("🚀 Train & Predict", use_container_width=True)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">About this Model</div>
            <div style="color:#e2e8f0;font-size:14px;margin-top:8px">
            This ML prediction module uses historical OHLCV data along with technical features
            (SMA, EMA, RSI, MACD, Bollinger Bands) to predict future closing prices.
            The model learns patterns from historical data to forecast upcoming trends.
            </div>
            <div style="color:#f59e0b;font-size:12px;margin-top:12px">
            ⚠️ Predictions are for educational purposes only. Not financial advice.
            </div>
        </div>
        """, unsafe_allow_html=True)

    if train_btn:
        with st.spinner("Training model... This may take a moment ⚙️"):
            results = train_predict_model(df, model_type, forecast_days, test_size / 100)

        if results is None:
            st.error("Model training failed. Try a different model or increase date range.")
            return

        # Metrics
        st.markdown("### 📊 Model Performance")
        mc1, mc2, mc3, mc4 = st.columns(4)
        with mc1:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">R² Score</div>
                <div class="metric-value">{results['r2']:.4f}</div>
            </div>""", unsafe_allow_html=True)
        with mc2:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">MAE</div>
                <div class="metric-value">${results['mae']:.2f}</div>
            </div>""", unsafe_allow_html=True)
        with mc3:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">RMSE</div>
                <div class="metric-value">${results['rmse']:.2f}</div>
            </div>""", unsafe_allow_html=True)
        with mc4:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">MAPE</div>
                <div class="metric-value">{results['mape']:.2f}%</div>
            </div>""", unsafe_allow_html=True)

        # Prediction Chart
        st.markdown("### 🔮 Prediction Results")
        st.plotly_chart(plot_prediction(results, ticker, forecast_days), use_container_width=True)

        # Forecast Table
        st.markdown("### 📅 Forecasted Prices")
        forecast_df = pd.DataFrame({
            'Date': results['forecast_dates'],
            'Predicted Price': [f"${p:.2f}" for p in results['forecast_prices']],
        })
        st.dataframe(forecast_df, use_container_width=True, hide_index=True)


# ─── Portfolio Page ──────────────────────────────────────────────
def render_portfolio():
    st.markdown("## 💼 Portfolio Manager")

    portfolio = load_portfolio()

    # Add Stock Form
    st.markdown("### ➕ Add Stock to Portfolio")
    col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
    with col1:
        new_ticker = st.text_input("Ticker", placeholder="AAPL").upper()
    with col2:
        shares = st.number_input("Shares", min_value=0.01, value=1.0, step=0.01)
    with col3:
        buy_price = st.number_input("Buy Price ($)", min_value=0.01, value=100.0, step=0.01)
    with col4:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Add", use_container_width=True):
            if new_ticker:
                msg = add_stock_to_portfolio(portfolio, new_ticker, shares, buy_price)
                st.success(msg)
                st.rerun()

    st.markdown("---")

    if not portfolio:
        st.info("📂 Your portfolio is empty. Add stocks above to get started!")
        return

    # Calculate current values
    with st.spinner("Fetching current prices..."):
        metrics = calculate_portfolio_metrics(portfolio)

    if not metrics:
        st.warning("Could not calculate metrics. Check your internet connection.")
        return

    # Portfolio Summary
    total_invested = metrics['total_invested']
    total_current = metrics['total_current']
    total_pl = metrics['total_pl']
    total_pl_pct = metrics['total_pl_pct']

    st.markdown("### 📊 Portfolio Summary")
    sc1, sc2, sc3, sc4 = st.columns(4)
    with sc1:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">Total Invested</div>
            <div class="metric-value">{format_currency(total_invested)}</div>
        </div>""", unsafe_allow_html=True)
    with sc2:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">Current Value</div>
            <div class="metric-value">{format_currency(total_current)}</div>
        </div>""", unsafe_allow_html=True)
    with sc3:
        color = "positive" if total_pl >= 0 else "negative"
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">Total P&L</div>
            <div class="metric-value {color}">{format_currency(total_pl)}</div>
        </div>""", unsafe_allow_html=True)
    with sc4:
        color = "positive" if total_pl_pct >= 0 else "negative"
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">Return %</div>
            <div class="metric-value {color}">{format_percentage(total_pl_pct)}</div>
        </div>""", unsafe_allow_html=True)

    # Charts
    col_pie, col_perf = st.columns(2)
    with col_pie:
        st.plotly_chart(plot_portfolio_pie(metrics['holdings']), use_container_width=True)
    with col_perf:
        st.plotly_chart(plot_portfolio_performance(metrics['holdings']), use_container_width=True)

    # Holdings Table
    st.markdown("### 📋 Holdings")
    for stock in metrics['holdings']:
        col_t, col_s, col_bp, col_cp, col_pl, col_plp, col_val, col_rm = st.columns([1, 1, 1.2, 1.2, 1.2, 1.2, 1.2, 1])
        pl_color = "#10b981" if stock['pl'] >= 0 else "#ef4444"
        with col_t: st.markdown(f"**{stock['ticker']}**")
        with col_s: st.write(f"{stock['shares']:.2f}")
        with col_bp: st.write(f"${stock['buy_price']:.2f}")
        with col_cp: st.write(f"${stock['current_price']:.2f}")
        with col_pl: st.markdown(f"<span style='color:{pl_color}'>${stock['pl']:.2f}</span>", unsafe_allow_html=True)
        with col_plp: st.markdown(f"<span style='color:{pl_color}'>{stock['pl_pct']:.2f}%</span>", unsafe_allow_html=True)
        with col_val: st.write(f"${stock['current_value']:.2f}")
        with col_rm:
            if st.button("🗑️", key=f"rm_{stock['ticker']}"):
                remove_stock_from_portfolio(portfolio, stock['ticker'])
                st.rerun()


# ─── News Page ───────────────────────────────────────────────────
def render_news(ticker):
    st.markdown("## 📰 Market News")

    col1, col2 = st.columns([3, 1])
    with col2:
        news_ticker = st.text_input("News for:", value=ticker)
    with col1:
        st.markdown(f"### Latest news for **{news_ticker}**")

    with st.spinner("Fetching news..."):
        articles = fetch_news(news_ticker)

    if not articles:
        st.warning("No news found. Try a different ticker or check your connection.")
        return

    for article in articles:
        title = article.get('title', 'No title')
        publisher = article.get('publisher', 'Unknown')
        link = article.get('link', '#')
        pub_time = article.get('providerPublishTime', None)
        if pub_time:
            from datetime import datetime
            pub_date = datetime.fromtimestamp(pub_time).strftime('%b %d, %Y %H:%M')
        else:
            pub_date = "Recent"

        st.markdown(f"""
        <div class="news-card">
            <div class="news-title">{title}</div>
            <div class="news-meta">📰 {publisher} &nbsp;|&nbsp; 🕐 {pub_date}</div>
            <div class="news-link" style="margin-top:8px">
                <a href="{link}" target="_blank">Read Full Article →</a>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ─── Export Page ─────────────────────────────────────────────────
def render_export(ticker, period, interval):
    st.markdown("## 📤 Export Data")

    with st.spinner("Fetching data..."):
        df, error = fetch_stock_data(ticker, period, interval)

    if error or df is None or df.empty:
        st.error("Could not fetch data for export.")
        return

    # Add indicators
    df['SMA_20'] = calculate_sma(df['Close'], 20)
    df['SMA_50'] = calculate_sma(df['Close'], 50)
    df['EMA_12'] = calculate_ema(df['Close'], 12)
    df['RSI'] = calculate_rsi(df['Close'])
    df['MACD'], df['Signal'], _ = calculate_macd(df['Close'])
    df['BB_Upper'], df['BB_Middle'], df['BB_Lower'] = calculate_bollinger_bands(df['Close'])
    df['Daily_Return'] = df['Close'].pct_change() * 100

    st.success(f"✅ Data ready: {len(df)} rows for **{ticker}**")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📊 CSV Export")
        csv = df.reset_index().to_csv(index=False)
        st.download_button(
            label="⬇️ Download Historical Data (CSV)",
            data=csv,
            file_name=f"{ticker}_stock_data_{period}.csv",
            mime="text/csv",
            use_container_width=True
        )

        # Stats export
        stats_data = {
            'Ticker': ticker,
            'Period': period,
            'Start Date': str(df.index[0].date()),
            'End Date': str(df.index[-1].date()),
            'Start Price': f"${df['Close'].iloc[0]:.2f}",
            'End Price': f"${df['Close'].iloc[-1]:.2f}",
            'Total Return': f"{(df['Close'].iloc[-1]/df['Close'].iloc[0]-1)*100:.2f}%",
            'Max Price': f"${df['High'].max():.2f}",
            'Min Price': f"${df['Low'].min():.2f}",
            'Avg Volume': f"{df['Volume'].mean():,.0f}",
            'Volatility (Ann.)': f"{df['Close'].pct_change().std()*np.sqrt(252)*100:.2f}%",
        }
        stats_csv = pd.DataFrame([stats_data]).to_csv(index=False)
        st.download_button(
            label="⬇️ Download Summary Report (CSV)",
            data=stats_csv,
            file_name=f"{ticker}_summary_report.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        st.markdown("### 📋 Data Preview")
        preview = df[['Open', 'High', 'Low', 'Close', 'Volume', 'RSI', 'SMA_20', 'SMA_50']].tail(15).copy()
        preview.index = preview.index.strftime('%Y-%m-%d')
        st.dataframe(preview.round(2), use_container_width=True)

    st.markdown("---")
    st.markdown("### 📈 Export Charts")
    col_c1, col_c2 = st.columns(2)
    with col_c1:
        fig = plot_candlestick(df, ticker)
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Right-click chart → Save Image to download")
    with col_c2:
        fig2 = plot_moving_averages(df, ticker)
        st.plotly_chart(fig2, use_container_width=True)
        st.caption("Right-click chart → Save Image to download")


# ─── Main Entry Point ────────────────────────────────────────────
def main():
    load_css()
    page, ticker, period, interval = render_sidebar()

    if page == "🏠 Dashboard":
        render_dashboard(ticker, period, interval)
    elif page == "📊 Stock Analysis":
        render_analysis(ticker, period, interval)
    elif page == "🤖 ML Prediction":
        render_prediction(ticker, period, interval)
    elif page == "💼 Portfolio":
        render_portfolio()
    elif page == "📰 Market News":
        render_news(ticker)
    elif page == "📤 Export Data":
        render_export(ticker, period, interval)


if __name__ == "__main__":
    main()
