#!/bin/bash

echo "=========================================="
echo "🚀 NSE Trading Assistant - Quick Start"
echo "=========================================="
echo ""

# Activate virtual environment
if [ -d ".venv" ]; then
    echo "✅ Activating virtual environment..."
    source .venv/bin/activate
else
    echo "❌ Virtual environment not found!"
    echo "   Run: python3 -m venv .venv"
    exit 1
fi

# Install dependencies
echo "📦 Checking dependencies..."
pip install -q python-dotenv 2>/dev/null

# Kill existing server
echo "🔍 Checking for existing server..."
pkill -9 uvicorn 2>/dev/null
sleep 1

echo ""
echo "=========================================="
echo "✅ Starting server..."
echo "=========================================="
echo ""
echo "📍 URLs:"
echo "   Dashboard: http://127.0.0.1:8000/dashboard"
echo "   API Docs:  http://127.0.0.1:8000/docs"
echo "   Health:    http://127.0.0.1:8000/health"
echo ""
echo "⏳ Please wait for 'Application startup complete' message..."
echo ""
echo "Press Ctrl+C to stop the server"
echo ""
echo "=========================================="
echo ""

# Start server
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
