import pandas as pd
import yfinance as yf
from typing import Optional
import warnings
warnings.filterwarnings('ignore')

def load_stock_data(ticker: str, period: str = "1y", interval: str = "1d") -> pd.DataFrame:
    """
    Download live stock data from Yahoo Finance.

    Args:
        ticker: Stock ticker symbol (e.g. "AAPL", "TSLA", "MSFT")
        period: Data period ("1d", "5d", "1mo", "3mo", "6mo", "1y", "2y", "5y", "10y", "ytd", "max")
        interval: Data frequency ("1m", "2m", "5m", "15m", "30m", "60m", "90m", "1h", "1d", "5d", "1wk", "1mo", "3mo")

    Returns:
        DataFrame with OHLCV data and Date index
    """
    try:
        # Download data from Yahoo Finance
        df = yf.download(ticker, period=period, interval=interval, auto_adjust=True, progress=False)
        
        if df.empty:
            raise ValueError(f"No data found for ticker: {ticker}")
        
        # Reset index to make Date a column
        df.reset_index(inplace=True)
        
        # Ensure Date column exists and is datetime
        if 'Date' not in df.columns and 'Datetime' in df.columns:
            df.rename(columns={'Datetime': 'Date'}, inplace=True)
        
        df['Date'] = pd.to_datetime(df['Date'])
        
        # Sort by date
        df = df.sort_values('Date').reset_index(drop=True)
        
        return df
        
    except Exception as e:
        print(f"Error downloading data for {ticker}: {str(e)}")
        return pd.DataFrame()

def get_stock_info(ticker: str) -> dict:
    """
    Get basic stock information.
    
    Args:
        ticker: Stock ticker symbol
        
    Returns:
        Dictionary with stock information
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        return {
            'name': info.get('longName', ticker),
            'sector': info.get('sector', 'N/A'),
            'industry': info.get('industry', 'N/A'),
            'market_cap': info.get('marketCap', 'N/A'),
            'current_price': info.get('currentPrice', 'N/A'),
            'previous_close': info.get('previousClose', 'N/A'),
            'volume': info.get('volume', 'N/A')
        }
    except Exception as e:
        print(f"Error getting info for {ticker}: {str(e)}")
        return {}

def validate_ticker(ticker: str) -> bool:
    """
    Validate if a ticker symbol exists.
    
    Args:
        ticker: Stock ticker symbol
        
    Returns:
        True if ticker is valid, False otherwise
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        return info.get('symbol') is not None
    except:
        return False
