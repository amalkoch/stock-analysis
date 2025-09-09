#!/usr/bin/env python3
"""
Setup script for Stock Market Analysis Dashboard
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def main():
    """Main setup function."""
    print("🚀 Setting up Stock Market Analysis Dashboard")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    
    print(f"✅ Python {sys.version.split()[0]} detected")
    
    # Create virtual environment
    if not os.path.exists("venv"):
        if not run_command("python3 -m venv venv", "Creating virtual environment"):
            sys.exit(1)
    else:
        print("✅ Virtual environment already exists")
    
    # Activate virtual environment and install packages
    if os.name == 'nt':  # Windows
        activate_cmd = "venv\\Scripts\\activate"
        pip_cmd = "venv\\Scripts\\pip"
    else:  # Unix/Linux/macOS
        activate_cmd = "source venv/bin/activate"
        pip_cmd = "venv/bin/pip"
    
    # Install requirements
    if not run_command(f"{pip_cmd} install --upgrade pip", "Upgrading pip"):
        sys.exit(1)
    
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Installing dependencies"):
        sys.exit(1)
    
    # Test installation
    test_imports = [
        "import pandas",
        "import numpy", 
        "import matplotlib",
        "import yfinance",
        "import streamlit",
        "import plotly",
        "import sklearn"
    ]
    
    print("🧪 Testing installation...")
    for import_cmd in test_imports:
        if not run_command(f"{pip_cmd} run python -c \"{import_cmd}\"", f"Testing {import_cmd.split()[1]}"):
            print(f"⚠️  Warning: {import_cmd.split()[1]} import failed")
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Activate the virtual environment:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    
    print("\n2. Run the command-line interface:")
    print("   python -m src.main AAPL")
    
    print("\n3. Or launch the web dashboard:")
    print("   streamlit run src/app.py")
    
    print("\n📚 For more information, see README.md")
    print("=" * 50)

if __name__ == "__main__":
    main()
