#!/bin/bash

echo "=================================================="
echo "🚀 Starting NSE Trading Dashboard Server"
echo "=================================================="

# Kill any existing server on port 8000
echo ""
echo "🔍 Checking for existing server..."
PID=$(lsof -ti:8000 2>/dev/null)
if [ ! -z "$PID" ]; then
    echo "⚠️  Found existing server (PID: $PID), stopping it..."
    kill $PID
    sleep 2
    echo "✅ Stopped existing server"
else
    echo "✅ No existing server found"
fi

# Verify instrument cache
echo ""
echo "📥 Verifying instrument cache..."
.venv/bin/python3 -c "from app.utils.instrument_cache import get_symbol_token; token = get_symbol_token('RELIANCE'); print(f'✅ Cache working - RELIANCE token: {token}' if token else '❌ Cache not working')"

# Start server
echo ""
echo "🚀 Starting uvicorn server..."
echo "   URL: http://localhost:8000/dashboard"
echo "   Press Ctrl+C to stop"
echo ""
echo "=================================================="
echo ""

.venv/bin/python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
