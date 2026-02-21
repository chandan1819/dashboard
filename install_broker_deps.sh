#!/bin/bash

echo "Installing broker integration dependencies..."
echo ""

# Activate virtual environment
source .venv/bin/activate

# Install packages
pip install smartapi-python==1.4.8
pip install pyotp==2.9.0
pip install logzero==1.7.0
pip install python-dotenv==1.0.0

echo ""
echo "✅ Installation complete!"
echo ""
echo "Now restart your server:"
echo "  1. Press Ctrl+C to stop current server"
echo "  2. Run: python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
echo "  3. Refresh browser (F5)"
