import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from typing import List, Optional

def add_moving_averages(df: pd.DataFrame, windows: List[int] = [20, 50, 200]) -> pd.DataFrame:
    """
    Add Simple Moving Averages to the dataframe.
    
    Args:
        df: DataFrame with stock data
        windows: List of window sizes for moving averages
        
    Returns:
        DataFrame with moving average columns added
    """
    df = df.copy()
    
    for window in windows:
        df[f'SMA_{window}'] = df['Close'].rolling(window=window).mean()
        df[f'EMA_{window}'] = df['Close'].ewm(span=window).mean()
    
    return df

def add_volatility(df: pd.DataFrame, window: int = 20) -> pd.DataFrame:
    """
    Add volatility indicators to the dataframe.
    
    Args:
        df: DataFrame with stock data
        window: Window size for volatility calculation
        
    Returns:
        DataFrame with volatility columns added
    """
    df = df.copy()
    
    # Calculate daily returns
    df['Returns'] = df['Close'].pct_change()
    
    # Rolling volatility (annualized)
    df['Volatility'] = df['Returns'].rolling(window=window).std() * np.sqrt(252)
    
    # Bollinger Bands
    bb_middle = df['Close'].rolling(window=window).mean()
    bb_std = df['Close'].rolling(window=window).std()
    df['BB_Middle'] = bb_middle
    df['BB_Upper'] = bb_middle + (bb_std * 2)
    df['BB_Lower'] = bb_middle - (bb_std * 2)
    
    # RSI (Relative Strength Index)
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))
    
    return df

def regression_trend(df: pd.DataFrame, window: int = 30) -> pd.DataFrame:
    """
    Add regression trend analysis to the dataframe.
    
    Args:
        df: DataFrame with stock data
        window: Window size for regression calculation
        
    Returns:
        DataFrame with trend slope column added
    """
    df = df.copy()
    
    slopes = []
    r_squared = []
    
    for i in range(len(df)):
        if i < window:
            slopes.append(np.nan)
            r_squared.append(np.nan)
        else:
            # Get the last 'window' data points
            y = df['Close'].iloc[i-window:i].values.reshape(-1, 1)
            x = np.arange(window).reshape(-1, 1)
            
            # Fit linear regression
            model = LinearRegression().fit(x, y)
            slope = model.coef_[0][0]
            score = model.score(x, y)
            
            slopes.append(slope)
            r_squared.append(score)
    
    df['TrendSlope'] = slopes
    df['TrendR2'] = r_squared
    
    return df

def add_macd(df: pd.DataFrame, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
    """
    Add MACD (Moving Average Convergence Divergence) indicator.
    
    Args:
        df: DataFrame with stock data
        fast: Fast EMA period
        slow: Slow EMA period
        signal: Signal line EMA period
        
    Returns:
        DataFrame with MACD columns added
    """
    df = df.copy()
    
    # Calculate EMAs
    ema_fast = df['Close'].ewm(span=fast).mean()
    ema_slow = df['Close'].ewm(span=slow).mean()
    
    # MACD line
    df['MACD'] = ema_fast - ema_slow
    
    # Signal line
    df['MACD_Signal'] = df['MACD'].ewm(span=signal).mean()
    
    # Histogram
    df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
    
    return df

def add_trading_signals(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add basic trading signals based on moving averages and MACD.
    
    Args:
        df: DataFrame with stock data and indicators
        
    Returns:
        DataFrame with signal columns added
    """
    df = df.copy()
    
    # Moving average crossover signals
    if 'SMA_20' in df.columns and 'SMA_50' in df.columns:
        df['MA_Signal'] = np.where(df['SMA_20'] > df['SMA_50'], 1, -1)
    
    # MACD signals
    if 'MACD' in df.columns and 'MACD_Signal' in df.columns:
        df['MACD_Signal_Line'] = np.where(df['MACD'] > df['MACD_Signal'], 1, -1)
    
    # RSI signals
    if 'RSI' in df.columns:
        df['RSI_Signal'] = np.where(df['RSI'] > 70, -1, np.where(df['RSI'] < 30, 1, 0))
    
    # Combined signal
    signal_columns = [col for col in df.columns if str(col).endswith('_Signal') or str(col).endswith('_Signal_Line')]
    if signal_columns:
        df['Combined_Signal'] = df[signal_columns].sum(axis=1)
    
    return df

def calculate_returns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate various return metrics.
    
    Args:
        df: DataFrame with stock data
        
    Returns:
        DataFrame with return columns added
    """
    df = df.copy()
    
    # Daily returns
    df['Daily_Return'] = df['Close'].pct_change()
    
    # Cumulative returns
    df['Cumulative_Return'] = (1 + df['Daily_Return']).cumprod() - 1
    
    # Log returns
    df['Log_Return'] = np.log(df['Close'] / df['Close'].shift(1))
    
    # Rolling returns (30-day)
    df['Rolling_Return_30d'] = df['Close'].pct_change(30)
    
    return df
