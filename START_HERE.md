# 🚀 START HERE - Quick Server Start Guide

## The dashboard is not loading because the server needs to be started manually.

### Step 1: Open Terminal

Open a new terminal window in your project directory:
```
/Users/aadityasinha/code/Dashboard/dashboard
```

### Step 2: Run These Commands

Copy and paste these commands one by one:

```bash
# Activate virtual environment
source .venv/bin/activate

# Install missing dependencies (if any)
pip install python-dotenv smartapi-python pyotp logzero

# Start the server
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Step 3: Wait for Server to Start

You should see output like:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to stop)
INFO:     Started reloader process [12345] using StatReload
INFO:     Started server process [12346]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Step 4: Open Dashboard

Once you see "Application startup complete", open your browser and go to:
```
http://127.0.0.1:8000/dashboard
```

---

## If You Get Errors

### Error: "ModuleNotFoundError"

```bash
# Install all dependencies
pip install -r requirements.txt
```

### Error: "Address already in use"

```bash
# Kill existing server
pkill -9 uvicorn

# Try again
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Error: "No module named 'app'"

```bash
# Make sure you're in the right directory
pwd
# Should show: /Users/aadityasinha/code/Dashboard/dashboard

# If not, cd to the right directory
cd /Users/aadityasinha/code/Dashboard/dashboard
```

---

## Alternative: Use Different Port

If port 8000 is busy:

```bash
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

Then open: `http://127.0.0.1:8001/dashboard`

---

## Quick Test

Before starting the full server, test if everything works:

```bash
# Test 1: Check Python
python3 --version

# Test 2: Check virtual environment
which python3

# Test 3: Check FastAPI
python3 -c "import fastapi; print('FastAPI OK')"

# Test 4: Try importing app (this might take a moment)
python3 -c "from app.main import app; print('App OK')"
```

If all tests pass, start the server!

---

## What to Expect

When the dashboard loads, you should see:
- ✅ Live Signals Dashboard title
- ✅ Broker connection status bar
- ✅ Summary cards (Total Signals, Buy Count, etc.)
- ✅ Signals table with Buy/Sell buttons
- ✅ Auto-refresh every 25 seconds

---

## Need Help?

1. Make sure you're in the project directory
2. Make sure virtual environment is activated
3. Make sure all dependencies are installed
4. Check for error messages in terminal
5. Try a different port if 8000 is busy

---

**The server MUST be running for the dashboard to work!**

Keep the terminal window open while using the dashboard.
Press Ctrl+C to stop the server when done.
