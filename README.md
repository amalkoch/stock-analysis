# 📈 Stock Market Analysis Dashboard

A comprehensive Python application for analyzing stock market data with both command-line and web interfaces. This project provides real-time stock analysis using technical indicators, moving averages, volatility metrics, and regression analysis.

## 🚀 Features

### Core Analysis
- **Live Data Fetching**: Real-time stock data from Yahoo Finance
- **Technical Indicators**: Moving averages (SMA, EMA), MACD, RSI, Bollinger Bands
- **Volatility Analysis**: Risk assessment and volatility trends
- **Regression Analysis**: Trend slope analysis and pattern recognition
- **Trading Signals**: Buy/sell signals based on technical analysis
- **Return Analysis**: Daily, cumulative, and rolling returns

### Interfaces
- **Command Line Interface**: Full-featured CLI with argument parsing
- **Web Dashboard**: Interactive Streamlit application with real-time charts
- **Data Export**: CSV download functionality

### Visualizations
- **Interactive Charts**: Plotly-based candlestick charts and technical indicators
- **Static Plots**: Matplotlib-based comprehensive analysis charts
- **Dashboard View**: Multi-panel analysis dashboard

## 📁 Project Structure

```
stockmarket/
├── src/
│   ├── __init__.py              # Package initialization
│   ├── data_loader.py           # Data fetching and validation
│   ├── indicators.py            # Technical indicators calculation
│   ├── visualization.py         # Chart generation and plotting
│   ├── main.py                  # Command-line interface
│   └── app.py                   # Streamlit web application
├── requirements.txt             # Python dependencies
└── README.md                   # This file
```

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd /path/to/your/projects
   # If you have the files, navigate to the stockmarket directory
   cd stockmarket
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   python -c "import pandas, numpy, matplotlib, yfinance, streamlit, plotly; print('All packages installed successfully!')"
   ```

## 🎯 Usage

### Command Line Interface

#### Basic Usage
```bash
# Analyze Apple stock with default settings (1 year, daily data)
python -m src.main AAPL

# Analyze Tesla for 6 months
python -m src.main TSLA --period 6mo

# Analyze Microsoft with hourly data
python -m src.main MSFT --interval 1h

# Analyze without showing plots
python -m src.main GOOGL --no-plots

# Analyze and save plots to files
python -m src.main AMZN --save-plots
```

#### Advanced Options
```bash
# Show only stock information
python -m src.main AAPL --info-only

# Custom period and interval
python -m src.main TSLA --period 2y --interval 1d

# Help and examples
python -m src.main --help
```

#### Available Periods
- `1d`, `5d`, `1mo`, `3mo`, `6mo`, `1y`, `2y`, `5y`, `10y`, `ytd`, `max`

#### Available Intervals
- `1m`, `2m`, `5m`, `15m`, `30m`, `60m`, `90m`, `1h`, `1d`, `5d`, `1wk`, `1mo`, `3mo`

### Web Dashboard (Streamlit)

1. **Launch the web application**
   ```bash
   streamlit run src/app.py
   ```

2. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If it doesn't open automatically, manually navigate to the URL

3. **Use the dashboard**
   - Enter a stock ticker in the sidebar
   - Select your preferred time period and interval
   - Choose which analyses to include
   - Click "Run Analysis" to generate insights

#### Dashboard Features
- **Interactive Charts**: Zoom, pan, and hover over data points
- **Multiple Tabs**: Price analysis, technical indicators, volatility, trading signals
- **Real-time Data**: Live stock data from Yahoo Finance
- **Export Functionality**: Download data as CSV
- **Responsive Design**: Works on desktop and mobile devices

## 📊 Technical Indicators

### Moving Averages
- **Simple Moving Average (SMA)**: 20, 50, 200-day periods
- **Exponential Moving Average (EMA)**: 20, 50, 200-day periods

### Volatility Indicators
- **Rolling Volatility**: 20-day annualized volatility
- **Bollinger Bands**: Upper, middle, and lower bands
- **Relative Strength Index (RSI)**: Momentum oscillator

### Trend Analysis
- **MACD**: Moving Average Convergence Divergence
- **Regression Trend**: Linear regression slope analysis
- **Trading Signals**: Buy/sell signals based on multiple indicators

### Return Analysis
- **Daily Returns**: Percentage change from previous day
- **Cumulative Returns**: Total return over time
- **Rolling Returns**: 30-day rolling returns

## 🎨 Visualization Features

### Interactive Charts (Plotly)
- Candlestick charts with moving averages
- Technical indicator overlays
- Zoom and pan functionality
- Hover data points for detailed information

### Static Charts (Matplotlib)
- Comprehensive analysis dashboards
- Multi-panel technical analysis
- Publication-ready figures
- Customizable styling

## 📈 Example Analysis

### Popular Stocks to Analyze
- **AAPL** - Apple Inc.
- **TSLA** - Tesla Inc.
- **MSFT** - Microsoft Corporation
- **GOOGL** - Alphabet Inc.
- **AMZN** - Amazon.com Inc.
- **NVDA** - NVIDIA Corporation
- **META** - Meta Platforms Inc.
- **NFLX** - Netflix Inc.

### Sample Commands
```bash
# Quick analysis of Apple
python -m src.main AAPL

# Detailed analysis of Tesla with saved plots
python -m src.main TSLA --period 1y --save-plots

# Intraday analysis of Microsoft
python -m src.main MSFT --period 5d --interval 1h

# Web dashboard for any stock
streamlit run src/app.py
```

## 🔧 Configuration

### Customizing Indicators
You can modify the indicators by editing `src/indicators.py`:
- Change moving average periods
- Adjust volatility calculation windows
- Modify MACD parameters
- Customize trading signal logic

### Styling Charts
Customize visualizations in `src/visualization.py`:
- Change color schemes
- Modify chart sizes
- Add custom indicators
- Adjust plot styling

## 🐛 Troubleshooting

### Common Issues

1. **Import Errors**
   ```bash
   # Make sure you're in the correct directory
   cd /path/to/stockmarket
   
   # Activate virtual environment
   source venv/bin/activate
   
   # Install missing packages
   pip install -r requirements.txt
   ```

2. **Data Loading Issues**
   - Check your internet connection
   - Verify the ticker symbol is correct
   - Try a different time period or interval

3. **Streamlit Issues**
   ```bash
   # Update Streamlit
   pip install --upgrade streamlit
   
   # Clear Streamlit cache
   streamlit cache clear
   ```

4. **Plot Display Issues**
   - For macOS: Install tkinter: `brew install python-tk`
   - For Linux: Install tkinter: `sudo apt-get install python3-tk`

### Performance Tips
- Use longer intervals (1d) for large time periods
- Limit data to recent periods for faster loading
- Close unused browser tabs when using Streamlit

## 📚 Dependencies

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **matplotlib**: Static plotting
- **yfinance**: Yahoo Finance data API
- **scikit-learn**: Machine learning algorithms
- **streamlit**: Web application framework
- **plotly**: Interactive plotting

## 🤝 Contributing

Feel free to contribute to this project by:
- Adding new technical indicators
- Improving visualization features
- Enhancing the web interface
- Adding new data sources
- Optimizing performance

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Yahoo Finance for providing free stock data
- Streamlit team for the excellent web framework
- Plotly for interactive visualization capabilities
- The Python data science community for amazing libraries

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Verify your Python and package versions
3. Ensure you have a stable internet connection
4. Try with different ticker symbols and time periods

---

**Happy Trading! 📈🚀**
