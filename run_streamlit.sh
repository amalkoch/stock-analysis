#!/bin/bash

# Stock Market Analysis Dashboard Launcher
# This script activates the virtual environment and launches the Streamlit app

echo "🚀 Starting Stock Market Analysis Dashboard..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup.py first."
    exit 1
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Check if Streamlit is installed
if ! command -v streamlit &> /dev/null; then
    echo "❌ Streamlit not found. Please run setup.py first."
    exit 1
fi

# Launch Streamlit app
echo "🌐 Launching web dashboard..."
echo "📱 The app will open in your browser at http://localhost:8501"
echo "⏹️  Press Ctrl+C to stop the server"
echo ""

streamlit run src/app.py
