import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
import numpy as np
from typing import Optional, List
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px

# Set matplotlib style
plt.style.use('seaborn-v0_8')
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

def plot_stock_price(df: pd.DataFrame, ticker: str, show_ma: bool = True) -> plt.Figure:
    """
    Plot stock price with moving averages.
    
    Args:
        df: DataFrame with stock data
        ticker: Stock ticker symbol
        show_ma: Whether to show moving averages
        
    Returns:
        Matplotlib figure
    """
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Plot closing price
    ax.plot(df['Date'], df['Close'], label='Close Price', linewidth=2, color='black')
    
    # Plot moving averages if available and requested
    if show_ma:
        ma_columns = [col for col in df.columns if str(col).startswith('SMA_') or str(col).startswith('EMA_')]
        colors = ['blue', 'red', 'green', 'orange', 'purple']
        
        for i, col in enumerate(ma_columns):
            if col in df.columns:
                color = colors[i % len(colors)]
                ax.plot(df['Date'], df[col], label=str(col), linewidth=1.5, alpha=0.8, color=color)
    
    ax.set_title(f'{ticker} Stock Price Analysis', fontsize=16, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Price ($)', fontsize=12)
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # Format x-axis dates
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    return fig

def plot_volatility(df: pd.DataFrame, ticker: str) -> plt.Figure:
    """
    Plot volatility indicators.
    
    Args:
        df: DataFrame with stock data
        ticker: Stock ticker symbol
        
    Returns:
        Matplotlib figure
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    # Plot volatility
    if 'Volatility' in df.columns:
        ax1.plot(df['Date'], df['Volatility'], color='red', linewidth=2, label='Volatility (20d)')
        ax1.set_title(f'{ticker} Volatility Trend', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Volatility', fontsize=12)
        ax1.legend()
        ax1.grid(True, alpha=0.3)
    
    # Plot Bollinger Bands
    if all(col in df.columns for col in ['BB_Upper', 'BB_Middle', 'BB_Lower']):
        ax2.plot(df['Date'], df['Close'], label='Close Price', linewidth=2, color='black')
        ax2.plot(df['Date'], df['BB_Upper'], label='BB Upper', linewidth=1, color='red', alpha=0.7)
        ax2.plot(df['Date'], df['BB_Middle'], label='BB Middle', linewidth=1, color='blue', alpha=0.7)
        ax2.plot(df['Date'], df['BB_Lower'], label='BB Lower', linewidth=1, color='red', alpha=0.7)
        ax2.fill_between(df['Date'], df['BB_Upper'], df['BB_Lower'], alpha=0.1, color='gray')
        ax2.set_title(f'{ticker} Bollinger Bands', fontsize=14, fontweight='bold')
        ax2.set_ylabel('Price ($)', fontsize=12)
        ax2.legend()
        ax2.grid(True, alpha=0.3)
    
    # Format x-axis dates
    for ax in [ax1, ax2]:
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45)
    
    plt.tight_layout()
    return fig

def plot_trend_analysis(df: pd.DataFrame, ticker: str) -> plt.Figure:
    """
    Plot trend analysis with regression slope and RSI.
    
    Args:
        df: DataFrame with stock data
        ticker: Stock ticker symbol
        
    Returns:
        Matplotlib figure
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    # Plot trend slope
    if 'TrendSlope' in df.columns:
        ax1.plot(df['Date'], df['TrendSlope'], color='green', linewidth=2, label='Trend Slope')
        ax1.axhline(0, color='black', linestyle='--', alpha=0.5)
        ax1.set_title(f'{ticker} Regression Trend Slope', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Slope', fontsize=12)
        ax1.legend()
        ax1.grid(True, alpha=0.3)
    
    # Plot RSI
    if 'RSI' in df.columns:
        ax2.plot(df['Date'], df['RSI'], color='purple', linewidth=2, label='RSI')
        ax2.axhline(70, color='red', linestyle='--', alpha=0.7, label='Overbought (70)')
        ax2.axhline(30, color='green', linestyle='--', alpha=0.7, label='Oversold (30)')
        ax2.axhline(50, color='black', linestyle='-', alpha=0.3)
        ax2.set_title(f'{ticker} RSI (Relative Strength Index)', fontsize=14, fontweight='bold')
        ax2.set_ylabel('RSI', fontsize=12)
        ax2.set_ylim(0, 100)
        ax2.legend()
        ax2.grid(True, alpha=0.3)
    
    # Format x-axis dates
    for ax in [ax1, ax2]:
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45)
    
    plt.tight_layout()
    return fig

def plot_macd(df: pd.DataFrame, ticker: str) -> plt.Figure:
    """
    Plot MACD indicator.
    
    Args:
        df: DataFrame with stock data
        ticker: Stock ticker symbol
        
    Returns:
        Matplotlib figure
    """
    if not all(col in df.columns for col in ['MACD', 'MACD_Signal', 'MACD_Histogram']):
        print("MACD data not available. Run add_macd() first.")
        return None
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    # Plot MACD and Signal line
    ax1.plot(df['Date'], df['MACD'], label='MACD', linewidth=2, color='blue')
    ax1.plot(df['Date'], df['MACD_Signal'], label='Signal', linewidth=2, color='red')
    ax1.axhline(0, color='black', linestyle='-', alpha=0.3)
    ax1.set_title(f'{ticker} MACD (Moving Average Convergence Divergence)', fontsize=14, fontweight='bold')
    ax1.set_ylabel('MACD', fontsize=12)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Plot MACD Histogram
    colors = ['green' if x >= 0 else 'red' for x in df['MACD_Histogram']]
    ax2.bar(df['Date'], df['MACD_Histogram'], color=colors, alpha=0.7, width=1)
    ax2.axhline(0, color='black', linestyle='-', alpha=0.3)
    ax2.set_title(f'{ticker} MACD Histogram', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Histogram', fontsize=12)
    ax2.grid(True, alpha=0.3)
    
    # Format x-axis dates
    for ax in [ax1, ax2]:
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45)
    
    plt.tight_layout()
    return fig

def plot_returns(df: pd.DataFrame, ticker: str) -> plt.Figure:
    """
    Plot return analysis.
    
    Args:
        df: DataFrame with stock data
        ticker: Stock ticker symbol
        
    Returns:
        Matplotlib figure
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    # Plot daily returns
    if 'Daily_Return' in df.columns:
        ax1.plot(df['Date'], df['Daily_Return'], linewidth=1, alpha=0.7, color='blue')
        ax1.axhline(0, color='black', linestyle='-', alpha=0.3)
        ax1.set_title(f'{ticker} Daily Returns', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Daily Return', fontsize=12)
        ax1.grid(True, alpha=0.3)
    
    # Plot cumulative returns
    if 'Cumulative_Return' in df.columns:
        ax2.plot(df['Date'], df['Cumulative_Return'], linewidth=2, color='green')
        ax2.axhline(0, color='black', linestyle='-', alpha=0.3)
        ax2.set_title(f'{ticker} Cumulative Returns', fontsize=14, fontweight='bold')
        ax2.set_ylabel('Cumulative Return', fontsize=12)
        ax2.grid(True, alpha=0.3)
    
    # Format x-axis dates
    for ax in [ax1, ax2]:
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45)
    
    plt.tight_layout()
    return fig

def create_interactive_candlestick(df: pd.DataFrame, ticker: str) -> go.Figure:
    """
    Create interactive candlestick chart using Plotly.
    
    Args:
        df: DataFrame with OHLC data
        ticker: Stock ticker symbol
        
    Returns:
        Plotly figure
    """
    fig = go.Figure(data=go.Candlestick(
        x=df['Date'],
        open=df['Open'],
        high=df['High'],
        low=df['Low'],
        close=df['Close'],
        name=ticker
    ))
    
    # Add moving averages if available
    ma_columns = [col for col in df.columns if str(col).startswith('SMA_') or str(col).startswith('EMA_')]
    colors = ['blue', 'red', 'green', 'orange', 'purple']
    
    for i, col in enumerate(ma_columns):
        if col in df.columns:
            color = colors[i % len(colors)]
            fig.add_trace(go.Scatter(
                x=df['Date'],
                y=df[col],
                mode='lines',
                name=str(col),
                line=dict(color=color, width=2)
            ))
    
    fig.update_layout(
        title=f'{ticker} Interactive Candlestick Chart',
        xaxis_title='Date',
        yaxis_title='Price ($)',
        template='plotly_white',
        height=600
    )
    
    return fig

def create_dashboard_summary(df: pd.DataFrame, ticker: str) -> plt.Figure:
    """
    Create a comprehensive dashboard with multiple subplots.
    
    Args:
        df: DataFrame with stock data
        ticker: Stock ticker symbol
        
    Returns:
        Matplotlib figure
    """
    fig = plt.figure(figsize=(16, 12))
    
    # Create subplots
    gs = fig.add_gridspec(3, 2, hspace=0.3, wspace=0.3)
    
    # Price chart with moving averages
    ax1 = fig.add_subplot(gs[0, :])
    ax1.plot(df['Date'], df['Close'], label='Close Price', linewidth=2, color='black')
    
    ma_columns = [col for col in df.columns if str(col).startswith('SMA_')]
    colors = ['blue', 'red', 'green']
    for i, col in enumerate(ma_columns[:3]):
        if col in df.columns:
            ax1.plot(df['Date'], df[col], label=str(col), linewidth=1.5, color=colors[i])
    
    ax1.set_title(f'{ticker} Stock Analysis Dashboard', fontsize=16, fontweight='bold')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Volume
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.bar(df['Date'], df['Volume'], alpha=0.7, color='gray')
    ax2.set_title('Volume')
    ax2.grid(True, alpha=0.3)
    
    # Volatility
    ax3 = fig.add_subplot(gs[1, 1])
    if 'Volatility' in df.columns:
        ax3.plot(df['Date'], df['Volatility'], color='red', linewidth=2)
        ax3.set_title('Volatility')
        ax3.grid(True, alpha=0.3)
    
    # RSI
    ax4 = fig.add_subplot(gs[2, 0])
    if 'RSI' in df.columns:
        ax4.plot(df['Date'], df['RSI'], color='purple', linewidth=2)
        ax4.axhline(70, color='red', linestyle='--', alpha=0.7)
        ax4.axhline(30, color='green', linestyle='--', alpha=0.7)
        ax4.set_title('RSI')
        ax4.set_ylim(0, 100)
        ax4.grid(True, alpha=0.3)
    
    # MACD
    ax5 = fig.add_subplot(gs[2, 1])
    if all(col in df.columns for col in ['MACD', 'MACD_Signal']):
        ax5.plot(df['Date'], df['MACD'], label='MACD', color='blue')
        ax5.plot(df['Date'], df['MACD_Signal'], label='Signal', color='red')
        ax5.set_title('MACD')
        ax5.legend()
        ax5.grid(True, alpha=0.3)
    
    # Format all subplots
    for ax in [ax1, ax2, ax3, ax4, ax5]:
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45)
    
    plt.tight_layout()
    return fig
