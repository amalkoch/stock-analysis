#!/usr/bin/env python3
"""
Stock Market Analysis - Command Line Interface
Main entry point for running stock analysis from command line.
"""

import sys
import argparse
from typing import Optional
import warnings
import pandas as pd
warnings.filterwarnings('ignore')

from .data_loader import load_stock_data, get_stock_info, validate_ticker
from .indicators import (
    add_moving_averages, add_volatility, regression_trend, 
    add_macd, add_trading_signals, calculate_returns
)
from .visualization import (
    plot_stock_price, plot_volatility, plot_trend_analysis,
    plot_macd, plot_returns, create_dashboard_summary
)

def print_stock_info(ticker: str):
    """Print basic stock information."""
    print(f"\n{'='*50}")
    print(f"STOCK INFORMATION: {ticker}")
    print(f"{'='*50}")
    
    info = get_stock_info(ticker)
    if info:
        for key, value in info.items():
            print(f"{key.replace('_', ' ').title()}: {value}")
    else:
        print("Unable to fetch stock information.")
    print(f"{'='*50}\n")

def run_analysis(ticker: str, period: str = "1y", interval: str = "1d", 
                show_plots: bool = True, save_plots: bool = False):
    """
    Run complete stock analysis.
    
    Args:
        ticker: Stock ticker symbol
        period: Data period
        interval: Data interval
        show_plots: Whether to display plots
        save_plots: Whether to save plots to files
    """
    print(f"Analyzing {ticker}...")
    print(f"Period: {period}, Interval: {interval}")
    
    # Validate ticker
    if not validate_ticker(ticker):
        print(f"Error: Invalid ticker symbol '{ticker}'")
        return
    
    # Load data
    print("Loading stock data...")
    df = load_stock_data(ticker, period=period, interval=interval)
    
    if df.empty:
        print(f"Error: No data found for {ticker}")
        return
    
    print(f"Loaded {len(df)} data points")
    print(f"Date range: {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}")
    
    # Add indicators
    print("Calculating technical indicators...")
    df = add_moving_averages(df)
    df = add_volatility(df)
    df = regression_trend(df)
    df = add_macd(df)
    df = add_trading_signals(df)
    df = calculate_returns(df)
    
    # Print summary statistics
    print_summary_stats(df, ticker)
    
    # Generate plots
    if show_plots or save_plots:
        print("Generating visualizations...")
        generate_plots(df, ticker, show_plots, save_plots)
    
    return df

def print_summary_stats(df, ticker: str):
    """Print summary statistics."""
    print(f"\n{'='*50}")
    print(f"SUMMARY STATISTICS: {ticker}")
    print(f"{'='*50}")
    
    # Basic stats
    try:
        current_price = float(df['Close'].iloc[-1])
        price_change = float(df['Close'].iloc[-1] - df['Close'].iloc[-2]) if len(df) > 1 else 0
        price_change_pct = float((price_change / df['Close'].iloc[-2]) * 100) if len(df) > 1 else 0
        
        print(f"Current Price: ${current_price:.2f}")
        print(f"Price Change: ${price_change:.2f} ({price_change_pct:+.2f}%)")
        print(f"52-Week High: ${float(df['Close'].max()):.2f}")
        print(f"52-Week Low: ${float(df['Close'].min()):.2f}")
    except Exception as e:
        print(f"Basic stats calculation error: {e}")
    
    # Volatility
    if 'Volatility' in df.columns:
        try:
            avg_volatility = df['Volatility'].mean()
            if not pd.isna(avg_volatility):
                print(f"Average Volatility: {avg_volatility:.2%}")
        except Exception as e:
            print(f"Volatility calculation error: {e}")
    
    # RSI
    if 'RSI' in df.columns:
        try:
            current_rsi = df['RSI'].iloc[-1]
            if not pd.isna(current_rsi):
                print(f"Current RSI: {current_rsi:.1f}")
        except Exception as e:
            print(f"RSI calculation error: {e}")
    
    # Returns
    if 'Daily_Return' in df.columns:
        try:
            avg_daily_return = df['Daily_Return'].mean()
            std_daily_return = df['Daily_Return'].std()
            if not pd.isna(avg_daily_return):
                print(f"Average Daily Return: {avg_daily_return:.2%}")
            if not pd.isna(std_daily_return):
                print(f"Daily Return Std Dev: {std_daily_return:.2%}")
        except Exception as e:
            print(f"Returns calculation error: {e}")
    
    # Cumulative return
    if 'Cumulative_Return' in df.columns:
        try:
            total_return = df['Cumulative_Return'].iloc[-1]
            if not pd.isna(total_return):
                print(f"Total Return: {total_return:.2%}")
        except Exception as e:
            print(f"Cumulative return calculation error: {e}")
    
    print(f"{'='*50}\n")

def generate_plots(df, ticker: str, show_plots: bool, save_plots: bool):
    """Generate and optionally save plots."""
    import matplotlib.pyplot as plt
    
    plots = [
        (plot_stock_price(df, ticker), f"{ticker}_price_analysis.png"),
        (plot_volatility(df, ticker), f"{ticker}_volatility.png"),
        (plot_trend_analysis(df, ticker), f"{ticker}_trend_analysis.png"),
        (plot_macd(df, ticker), f"{ticker}_macd.png"),
        (plot_returns(df, ticker), f"{ticker}_returns.png"),
        (create_dashboard_summary(df, ticker), f"{ticker}_dashboard.png")
    ]
    
    for plot_func, filename in plots:
        if plot_func is not None:
            fig = plot_func
            if save_plots:
                fig.savefig(filename, dpi=300, bbox_inches='tight')
                print(f"Saved: {filename}")
            if show_plots:
                plt.show()
            plt.close(fig)

def main():
    """Main function with command line argument parsing."""
    parser = argparse.ArgumentParser(
        description="Stock Market Analysis Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py AAPL                    # Analyze Apple stock
  python main.py TSLA --period 6mo      # Analyze Tesla for 6 months
  python main.py MSFT --interval 1h     # Analyze Microsoft with hourly data
  python main.py GOOGL --no-plots        # Analyze without showing plots
  python main.py AMZN --save-plots       # Analyze and save plots to files
        """
    )
    
    parser.add_argument('ticker', help='Stock ticker symbol (e.g., AAPL, TSLA, MSFT)')
    parser.add_argument('--period', default='1y', 
                       choices=['1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max'],
                       help='Data period (default: 1y)')
    parser.add_argument('--interval', default='1d',
                       choices=['1m', '2m', '5m', '15m', '30m', '60m', '90m', '1h', '1d', '5d', '1wk', '1mo', '3mo'],
                       help='Data interval (default: 1d)')
    parser.add_argument('--no-plots', action='store_true',
                       help='Run analysis without displaying plots')
    parser.add_argument('--save-plots', action='store_true',
                       help='Save plots to files')
    parser.add_argument('--info-only', action='store_true',
                       help='Show only stock information, no analysis')
    
    args = parser.parse_args()
    
    # Convert ticker to uppercase
    ticker = args.ticker.upper()
    
    try:
        if args.info_only:
            print_stock_info(ticker)
        else:
            df = run_analysis(
                ticker=ticker,
                period=args.period,
                interval=args.interval,
                show_plots=not args.no_plots,
                save_plots=args.save_plots
            )
            
            if df is not None:
                print(f"\nAnalysis complete for {ticker}!")
                print("Data saved in variable 'df' for further analysis.")
            else:
                print(f"Analysis failed for {ticker}")
                sys.exit(1)
                
    except KeyboardInterrupt:
        print("\nAnalysis interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
