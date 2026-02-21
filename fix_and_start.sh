#!/bin/bash
# One-command fix: installs packages and starts server

cd "$(dirname "$0")"

echo "🔧 Installing broker packages..."
source .venv/bin/activate
python3 -m pip install -q smartapi-python==1.4.8 pyotp==2.9.0 logzero==1.7.0 python-dotenv==1.0.0

echo "✅ Packages installed"
echo ""
echo "🧪 Testing imports..."
python3 test_imports.py

echo ""
echo "🚀 Starting server..."
echo "   Dashboard will be at: http://127.0.0.1:8000/dashboard"
echo "   Press Ctrl+C to stop"
echo ""

python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
