import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px
import warnings
warnings.filterwarnings('ignore')

# Import our modules
from data_loader import load_stock_data, get_stock_info, validate_ticker
from indicators import (
    add_moving_averages, add_volatility, regression_trend,
    add_macd, add_trading_signals, calculate_returns
)
from visualization import create_interactive_candlestick

# Page configuration
st.set_page_config(
    page_title="Stock Market Analysis Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #f0f2f6;
        border-radius: 4px 4px 0px 0px;
        gap: 1px;
        padding-left: 20px;
        padding-right: 20px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1f77b4;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown('<h1 class="main-header">📈 Stock Market Analysis Dashboard</h1>', unsafe_allow_html=True)

# Sidebar
st.sidebar.header("🔧 Settings")

# Input controls
ticker = st.sidebar.text_input("Stock Ticker", value="AAPL", help="Enter a stock ticker symbol (e.g., AAPL, TSLA, MSFT)")

col1, col2 = st.sidebar.columns(2)
with col1:
    period = st.selectbox("Period", ["1mo", "3mo", "6mo", "1y", "2y", "5y", "max"], index=3)
with col2:
    interval = st.selectbox("Interval", ["1d", "1h", "5m"], index=0)

# Analysis options
st.sidebar.subheader("Analysis Options")
show_ma = st.sidebar.checkbox("Show Moving Averages", value=True)
show_volatility = st.sidebar.checkbox("Show Volatility Analysis", value=True)
show_macd = st.sidebar.checkbox("Show MACD", value=True)
show_rsi = st.sidebar.checkbox("Show RSI", value=True)
show_signals = st.sidebar.checkbox("Show Trading Signals", value=False)

# Run analysis button
if st.sidebar.button("🚀 Run Analysis", type="primary"):
    if not ticker:
        st.error("Please enter a stock ticker symbol")
    else:
        ticker = ticker.upper()
        
        # Validate ticker
        if not validate_ticker(ticker):
            st.error(f"Invalid ticker symbol: {ticker}")
        else:
            # Load and process data
            with st.spinner(f"Loading data for {ticker}..."):
                df = load_stock_data(ticker, period=period, interval=interval)
                
                if df.empty:
                    st.error(f"No data found for {ticker}")
                else:
                    # Add indicators
                    df = add_moving_averages(df)
                    df = add_volatility(df)
                    df = regression_trend(df)
                    df = add_macd(df)
                    df = add_trading_signals(df)
                    df = calculate_returns(df)
                    
                    # Store in session state
                    st.session_state.df = df
                    st.session_state.ticker = ticker
                    st.session_state.analysis_complete = True

# Main content area
if 'analysis_complete' in st.session_state and st.session_state.analysis_complete:
    df = st.session_state.df
    ticker = st.session_state.ticker
    
    # Stock information
    st.subheader(f"📊 {ticker} Stock Information")
    
    # Get stock info
    info = get_stock_info(ticker)
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        current_price = float(df['Close'].iloc[-1])
        price_change = float(df['Close'].iloc[-1] - df['Close'].iloc[-2]) if len(df) > 1 else 0
        price_change_pct = float((price_change / df['Close'].iloc[-2]) * 100) if len(df) > 1 else 0
        
        st.metric(
            label="Current Price",
            value=f"${current_price:.2f}",
            delta=f"{price_change_pct:+.2f}%"
        )
    
    with col2:
        high_52w = float(df['Close'].max())
        st.metric(
            label="52-Week High",
            value=f"${high_52w:.2f}"
        )
    
    with col3:
        low_52w = float(df['Close'].min())
        st.metric(
            label="52-Week Low",
            value=f"${low_52w:.2f}"
        )
    
    with col4:
        if 'Volatility' in df.columns:
            avg_vol = float(df['Volatility'].mean())
            st.metric(
                label="Avg Volatility",
                value=f"{avg_vol:.1%}"
            )
    
    # Tabs for different analyses
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📈 Price Analysis", "📊 Technical Indicators", "📉 Volatility", "🎯 Trading Signals", "📋 Data Table"])
    
    with tab1:
        st.subheader("Price Chart with Moving Averages")
        
        # Create interactive candlestick chart
        fig_candlestick = create_interactive_candlestick(df, ticker)
        st.plotly_chart(fig_candlestick, use_container_width=True)
        
        # Price statistics
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Price Statistics")
            price_stats = {
                'Current Price': f"${float(df['Close'].iloc[-1]):.2f}",
                'Open': f"${float(df['Open'].iloc[-1]):.2f}",
                'High': f"${float(df['High'].iloc[-1]):.2f}",
                'Low': f"${float(df['Low'].iloc[-1]):.2f}",
                'Volume': f"{int(df['Volume'].iloc[-1]):,}",
                'Avg Volume (30d)': f"{float(df['Volume'].rolling(30).mean().iloc[-1]):,.0f}"
            }
            
            for key, value in price_stats.items():
                st.write(f"**{key}:** {value}")
        
        with col2:
            st.subheader("Moving Averages")
            if show_ma:
                ma_data = {}
                for col in df.columns:
                    if str(col).startswith('SMA_') or str(col).startswith('EMA_'):
                        ma_data[str(col)] = f"${float(df[col].iloc[-1]):.2f}"
                
                for key, value in ma_data.items():
                    st.write(f"**{key}:** {value}")
    
    with tab2:
        st.subheader("Technical Indicators")
        
        # Create subplots for technical indicators
        fig = make_subplots(
            rows=3, cols=1,
            subplot_titles=('MACD', 'RSI', 'Bollinger Bands'),
            vertical_spacing=0.1,
            row_heights=[0.4, 0.3, 0.3]
        )
        
        # MACD
        if show_macd and all(col in df.columns for col in ['MACD', 'MACD_Signal', 'MACD_Histogram']):
            fig.add_trace(
                go.Scatter(x=df['Date'], y=df['MACD'], name='MACD', line=dict(color='blue')),
                row=1, col=1
            )
            fig.add_trace(
                go.Scatter(x=df['Date'], y=df['MACD_Signal'], name='Signal', line=dict(color='red')),
                row=1, col=1
            )
            fig.add_trace(
                go.Bar(x=df['Date'], y=df['MACD_Histogram'], name='Histogram', 
                      marker_color=['green' if x >= 0 else 'red' for x in df['MACD_Histogram']]),
                row=1, col=1
            )
        
        # RSI
        if show_rsi and 'RSI' in df.columns:
            fig.add_trace(
                go.Scatter(x=df['Date'], y=df['RSI'], name='RSI', line=dict(color='purple')),
                row=2, col=1
            )
            fig.add_hline(y=70, line_dash="dash", line_color="red", row=2, col=1)
            fig.add_hline(y=30, line_dash="dash", line_color="green", row=2, col=1)
            fig.add_hline(y=50, line_dash="dot", line_color="gray", row=2, col=1)
        
        # Bollinger Bands
        if show_volatility and all(col in df.columns for col in ['BB_Upper', 'BB_Middle', 'BB_Lower']):
            fig.add_trace(
                go.Scatter(x=df['Date'], y=df['Close'], name='Close Price', line=dict(color='black')),
                row=3, col=1
            )
            fig.add_trace(
                go.Scatter(x=df['Date'], y=df['BB_Upper'], name='BB Upper', line=dict(color='red', dash='dash')),
                row=3, col=1
            )
            fig.add_trace(
                go.Scatter(x=df['Date'], y=df['BB_Middle'], name='BB Middle', line=dict(color='blue', dash='dash')),
                row=3, col=1
            )
            fig.add_trace(
                go.Scatter(x=df['Date'], y=df['BB_Lower'], name='BB Lower', line=dict(color='red', dash='dash')),
                row=3, col=1
            )
        
        fig.update_layout(height=800, showlegend=True, title_text=f"{ticker} Technical Indicators")
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("Volatility Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Volatility chart
            if 'Volatility' in df.columns:
                fig_vol = go.Figure()
                fig_vol.add_trace(
                    go.Scatter(x=df['Date'], y=df['Volatility'], name='Volatility', line=dict(color='red'))
                )
                fig_vol.update_layout(title=f"{ticker} Volatility", yaxis_title="Volatility")
                st.plotly_chart(fig_vol, use_container_width=True)
        
        with col2:
            # Returns distribution
            if 'Daily_Return' in df.columns:
                fig_returns = go.Figure()
                fig_returns.add_trace(
                    go.Histogram(x=df['Daily_Return'].dropna(), nbinsx=50, name='Daily Returns')
                )
                fig_returns.update_layout(title="Daily Returns Distribution", xaxis_title="Daily Return", yaxis_title="Frequency")
                st.plotly_chart(fig_returns, use_container_width=True)
        
        # Volatility statistics
        if 'Volatility' in df.columns:
            st.subheader("Volatility Statistics")
            vol_stats = {
                'Current Volatility': f"{float(df['Volatility'].iloc[-1]):.2%}",
                'Average Volatility': f"{float(df['Volatility'].mean()):.2%}",
                'Max Volatility': f"{float(df['Volatility'].max()):.2%}",
                'Min Volatility': f"{float(df['Volatility'].min()):.2%}",
                'Volatility Std Dev': f"{float(df['Volatility'].std()):.2%}"
            }
            
            for key, value in vol_stats.items():
                st.write(f"**{key}:** {value}")
    
    with tab4:
        st.subheader("Trading Signals")
        
        if show_signals:
            # Signal summary
            signal_cols = [col for col in df.columns if 'Signal' in col]
            
            if signal_cols:
                st.subheader("Current Signals")
                
                latest_signals = {}
                for col in signal_cols:
                    latest_signals[col] = df[col].iloc[-1]
                
                for signal, value in latest_signals.items():
                    if not pd.isna(value):
                        if value > 0:
                            st.success(f"**{signal}:** BUY ({value})")
                        elif value < 0:
                            st.error(f"**{signal}:** SELL ({value})")
                        else:
                            st.info(f"**{signal}:** HOLD ({value})")
            
            # Signal history
            if 'Combined_Signal' in df.columns:
                fig_signals = go.Figure()
                fig_signals.add_trace(
                    go.Scatter(x=df['Date'], y=df['Combined_Signal'], name='Combined Signal', line=dict(color='blue'))
                )
                fig_signals.add_hline(y=0, line_dash="dash", line_color="gray")
                fig_signals.update_layout(title=f"{ticker} Trading Signals", yaxis_title="Signal Strength")
                st.plotly_chart(fig_signals, use_container_width=True)
        else:
            st.info("Enable 'Show Trading Signals' in the sidebar to see signal analysis.")
    
    with tab5:
        st.subheader("Raw Data")
        
        # Data summary
        st.write(f"**Data Points:** {len(df)}")
        st.write(f"**Date Range:** {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}")
        
        # Display data
        st.dataframe(df.tail(20), use_container_width=True)
        
        # Download button
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download Data as CSV",
            data=csv,
            file_name=f"{ticker}_stock_data.csv",
            mime="text/csv"
        )

else:
    # Welcome message
    st.markdown("""
    ## Welcome to the Stock Market Analysis Dashboard! 🚀
    
    This interactive dashboard provides comprehensive stock market analysis including:
    
    - **📈 Price Analysis**: Interactive candlestick charts with moving averages
    - **📊 Technical Indicators**: MACD, RSI, Bollinger Bands, and more
    - **📉 Volatility Analysis**: Risk assessment and volatility trends
    - **🎯 Trading Signals**: Buy/sell signals based on technical analysis
    - **📋 Data Export**: Download raw data for further analysis
    
    ### How to use:
    1. Enter a stock ticker symbol in the sidebar (e.g., AAPL, TSLA, MSFT)
    2. Select your preferred time period and interval
    3. Choose which analyses to include
    4. Click "Run Analysis" to generate insights
    
    ### Popular tickers to try:
    - **AAPL** - Apple Inc.
    - **TSLA** - Tesla Inc.
    - **MSFT** - Microsoft Corporation
    - **GOOGL** - Alphabet Inc.
    - **AMZN** - Amazon.com Inc.
    - **NVDA** - NVIDIA Corporation
    """)
    
    # Sample analysis
    st.subheader("📊 Quick Sample Analysis")
    sample_tickers = ["AAPL", "TSLA", "MSFT", "GOOGL", "AMZN"]
    
    selected_sample = st.selectbox("Choose a sample ticker for quick analysis:", sample_tickers)
    
    if st.button("🔍 Analyze Sample"):
        with st.spinner(f"Loading data for {selected_sample}..."):
            df = load_stock_data(selected_sample, period="3mo", interval="1d")
            
            if not df.empty:
                df = add_moving_averages(df)
                df = add_volatility(df)
                
                # Quick price chart
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=df['Date'], y=df['Close'], name='Close Price', line=dict(color='blue')))
                fig.update_layout(title=f"{selected_sample} Price Chart (3 months)", xaxis_title="Date", yaxis_title="Price ($)")
                st.plotly_chart(fig, use_container_width=True)
                
                # Quick stats
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Current Price", f"${float(df['Close'].iloc[-1]):.2f}")
                with col2:
                    st.metric("3-Month High", f"${float(df['Close'].max()):.2f}")
                with col3:
                    st.metric("3-Month Low", f"${float(df['Close'].min()):.2f}")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>📈 Stock Market Analysis Dashboard | Built with Streamlit | Data provided by Yahoo Finance</p>
</div>
""", unsafe_allow_html=True)
