# Troubleshooting Guide

## Dashboard Not Loading

### Quick Fix Steps

**Step 1: Check if server is running**
```bash
# Check if port 8000 is in use
lsof -i:8000

# If nothing shows, server is not running
```

**Step 2: Start the server**
```bash
# Method 1: Using startup script
chmod +x start_server.sh
./start_server.sh

# Method 2: Manual start
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Step 3: Test the server**
```bash
# In a new terminal, test health endpoint
curl http://127.0.0.1:8000/health

# Should return: {"status":"ok"}
```

**Step 4: Open dashboard**
```
http://127.0.0.1:8000/dashboard
```

---

## Common Issues

### Issue 1: Server Won't Start

**Error: "Address already in use"**

```bash
# Find process using port 8000
lsof -i:8000

# Kill the process
kill -9 <PID>

# Or kill all uvicorn processes
pkill -9 uvicorn

# Then restart
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Error: "Module not found"**

```bash
# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Try again
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Error: "No module named 'app'"**

```bash
# Make sure you're in the project root directory
pwd
# Should show: /path/to/dashboard

# If not, cd to project root
cd /path/to/dashboard

# Then start server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Issue 2: Dashboard Shows Blank Page

**Check browser console:**
1. Open browser DevTools (F12)
2. Go to Console tab
3. Look for JavaScript errors
4. Refresh page (Ctrl+R)

**Check server logs:**
```bash
# If running in background
tail -f server.log

# Look for errors
```

**Try different browser:**
- Chrome/Chromium
- Firefox
- Safari
- Edge

### Issue 3: Signals Not Loading

**Check /signals endpoint:**
```bash
curl http://127.0.0.1:8000/signals
```

**Should return JSON with signals:**
```json
{
  "count": 15,
  "signals": [...],
  "best_to_trade": "..."
}
```

**If empty or error:**
1. Check if strategies are working
2. Verify data sources
3. Check server logs

### Issue 4: Can't Connect to Broker

**Check credentials:**
```bash
# Verify .env file exists
ls -la .env

# Check contents (without showing passwords)
cat .env | grep -v PASSWORD | grep -v TOTP
```

**Test authentication separately:**
```bash
python3 -c "
from app.brokers.angel_broker import AngelBroker, AngelBrokerConfig
import os
from dotenv import load_dotenv

load_dotenv()

config = AngelBrokerConfig(
    api_key=os.getenv('ANGEL_API_KEY'),
    client_code=os.getenv('ANGEL_CLIENT_CODE'),
    password=os.getenv('ANGEL_PASSWORD'),
    totp_token=os.getenv('ANGEL_TOTP_TOKEN'),
)

broker = AngelBroker(config)
if broker.authenticate():
    print('✅ Authentication successful!')
else:
    print('❌ Authentication failed!')
"
```

---

## Step-by-Step Debugging

### Debug Step 1: Test Python Environment

```bash
# Activate venv
source .venv/bin/activate

# Check Python version
python3 --version
# Should be 3.9+

# Test imports
python3 -c "import fastapi, uvicorn, pydantic"
echo $?
# Should print: 0
```

### Debug Step 2: Test App Import

```bash
python3 -c "from app.main import app; print('✅ App imports successfully')"
```

### Debug Step 3: Test Routes

```bash
python3 test_server.py
```

### Debug Step 4: Start Server with Debug

```bash
# Start with verbose logging
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 --log-level debug
```

### Debug Step 5: Test Each Endpoint

```bash
# Health check
curl http://127.0.0.1:8000/health

# Signals
curl http://127.0.0.1:8000/signals

# Dashboard (should return HTML)
curl http://127.0.0.1:8000/dashboard | head -20
```

---

## Platform-Specific Issues

### macOS

**Issue: Permission denied**
```bash
chmod +x start_server.sh
./start_server.sh
```

**Issue: Port blocked by firewall**
```bash
# Allow port 8000
# System Preferences → Security & Privacy → Firewall → Firewall Options
# Add Python/uvicorn
```

### Linux

**Issue: Port requires sudo**
```bash
# Use port 8000 (doesn't require sudo)
# Ports < 1024 require root
```

### Windows (if applicable)

**Issue: Scripts won't run**
```bash
# Use PowerShell or Git Bash
# Or run commands directly
```

---

## Verification Checklist

Run through this checklist:

- [ ] Virtual environment activated
- [ ] Dependencies installed (`pip list | grep fastapi`)
- [ ] In project root directory (`pwd`)
- [ ] Port 8000 is free (`lsof -i:8000`)
- [ ] No syntax errors (`python3 -m py_compile app/main.py`)
- [ ] App imports successfully (`python3 -c "from app.main import app"`)
- [ ] Server starts without errors
- [ ] Health endpoint works (`curl http://127.0.0.1:8000/health`)
- [ ] Signals endpoint works (`curl http://127.0.0.1:8000/signals`)
- [ ] Dashboard loads in browser

---

## Getting Help

### Collect Information

Before asking for help, collect:

1. **Error messages** (full text)
2. **Server logs** (`tail -50 server.log`)
3. **Python version** (`python3 --version`)
4. **OS version** (`uname -a`)
5. **Steps to reproduce**

### Check Logs

```bash
# Server log
tail -100 server.log

# System log (macOS)
tail -100 /var/log/system.log | grep python

# Check for errors
grep -i error server.log
```

---

## Quick Recovery

If everything is broken:

```bash
# 1. Stop all servers
pkill -9 uvicorn

# 2. Clean up
rm -f server.log
rm -f nohup.out

# 3. Reinstall dependencies
source .venv/bin/activate
pip install --upgrade -r requirements.txt

# 4. Test import
python3 -c "from app.main import app; print('OK')"

# 5. Start fresh
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 6. Test in browser
# http://127.0.0.1:8000/dashboard
```

---

## Still Not Working?

### Try Minimal Test

Create `test_minimal.py`:
```python
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/")
def home():
    return {"status": "ok"}

@app.get("/test", response_class=HTMLResponse)
def test():
    return "<h1>Test Page</h1>"
```

Run it:
```bash
uvicorn test_minimal:app --reload --port 8001
```

Visit: http://127.0.0.1:8001/test

If this works, the issue is with the main app.
If this doesn't work, the issue is with your Python/uvicorn setup.

---

## Contact Information

If you've tried everything:

1. Check all documentation files
2. Review error messages carefully
3. Test with minimal example
4. Check Python and package versions
5. Try on different port (8001, 8080, etc.)

---

**Most Common Solution:**

```bash
# Kill existing server
pkill -9 uvicorn

# Activate venv
source .venv/bin/activate

# Start server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Open browser
# http://127.0.0.1:8000/dashboard
```

**This solves 90% of issues!**
