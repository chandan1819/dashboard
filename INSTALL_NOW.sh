#!/bin/bash
# Simple installation script - just run: bash INSTALL_NOW.sh

echo "Installing broker packages..."

# Use the virtual environment's pip directly
.venv/bin/pip install smartapi-python==1.4.8
.venv/bin/pip install pyotp==2.9.0
.venv/bin/pip install logzero==1.7.0
.venv/bin/pip install python-dotenv==1.0.0

echo ""
echo "✅ Installation complete!"
echo ""
echo "Now run:"
echo "  .venv/bin/python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
