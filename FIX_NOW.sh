#!/bin/bash

echo "╔════════════════════════════════════════════════════════════╗"
echo "║  NSE Trading Assistant - Broker Integration Fix           ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Step 1: Check virtual environment
echo "Step 1: Checking virtual environment..."
if [ -d ".venv" ]; then
    echo "✅ Virtual environment found"
else
    echo "❌ Virtual environment not found!"
    echo "   Creating .venv..."
    python3 -m venv .venv
    echo "✅ Virtual environment created"
fi
echo ""

# Step 2: Activate and show Python info
echo "Step 2: Activating virtual environment..."
source .venv/bin/activate
echo "✅ Virtual environment activated"
echo "   Python: $(which python3)"
echo "   Version: $(python3 --version)"
echo ""

# Step 3: Upgrade pip
echo "Step 3: Upgrading pip..."
python3 -m pip install --upgrade pip --quiet
echo "✅ pip upgraded"
echo ""

# Step 4: Install broker packages
echo "Step 4: Installing broker packages..."
echo "   This may take 30-60 seconds..."
echo ""

python3 -m pip install smartapi-python==1.4.8 --quiet
if [ $? -eq 0 ]; then
    echo "   ✅ smartapi-python installed"
else
    echo "   ❌ smartapi-python failed"
fi

python3 -m pip install pyotp==2.9.0 --quiet
if [ $? -eq 0 ]; then
    echo "   ✅ pyotp installed"
else
    echo "   ❌ pyotp failed"
fi

python3 -m pip install logzero==1.7.0 --quiet
if [ $? -eq 0 ]; then
    echo "   ✅ logzero installed"
else
    echo "   ❌ logzero failed"
fi

python3 -m pip install python-dotenv==1.0.0 --quiet
if [ $? -eq 0 ]; then
    echo "   ✅ python-dotenv installed"
else
    echo "   ❌ python-dotenv failed"
fi

echo ""

# Step 5: Verify installation
echo "Step 5: Verifying installation..."
python3 test_imports.py

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║  Installation Complete!                                    ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "Next steps:"
echo ""
echo "1. Start the server:"
echo "   python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
echo ""
echo "2. Open browser:"
echo "   http://127.0.0.1:8000/dashboard"
echo ""
echo "3. Click 'Connect Broker' - the error should be gone!"
echo ""
