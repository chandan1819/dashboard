#!/bin/bash

echo "=========================================="
echo "Installing Broker Packages"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Show which Python is being used
echo ""
echo "Python location: $(which python3)"
echo "Python version: $(python3 --version)"
echo ""

# Install packages
echo "Installing packages..."
echo ""
python3 -m pip install --upgrade pip
python3 -m pip install smartapi-python==1.4.8
python3 -m pip install pyotp==2.9.0
python3 -m pip install logzero==1.7.0
python3 -m pip install python-dotenv==1.0.0

echo ""
echo "=========================================="
echo "Verifying Installation"
echo "=========================================="
echo ""

# Check installation
python3 check_installation.py

echo ""
echo "=========================================="
echo "Next Steps"
echo "=========================================="
echo ""
echo "1. Start the server:"
echo "   python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
echo ""
echo "2. Open browser:"
echo "   http://127.0.0.1:8000/dashboard"
echo ""
