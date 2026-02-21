# 🚨 GETTING ERROR? READ THIS

## The Error You're Seeing:
```
Broker integration not available
```

## The Fix (Copy & Paste):

### Method 1: One Command (Easiest)
```bash
cd /Users/aadityasinha/code/Dashboard/dashboard && source .venv/bin/activate && python3 -m pip install smartapi-python==1.4.8 pyotp==2.9.0 logzero==1.7.0 python-dotenv==1.0.0 && python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Method 2: Step by Step
```bash
cd /Users/aadityasinha/code/Dashboard/dashboard
source .venv/bin/activate
python3 -m pip install smartapi-python pyotp logzero python-dotenv
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Method 3: Use Script
```bash
cd /Users/aadityasinha/code/Dashboard/dashboard
bash fix_and_start.sh
```

## Then:
1. Open: http://127.0.0.1:8000/dashboard
2. Refresh browser (Cmd+R or F5)
3. Error should be gone!

## Still Not Working?

Run this to diagnose:
```bash
cd /Users/aadityasinha/code/Dashboard/dashboard
source .venv/bin/activate
python3 test_imports.py
```

Share the output and I'll help you fix it.

## Important:
- Make sure virtual environment is activated: `source .venv/bin/activate`
- After installing, RESTART the server (Ctrl+C then start again)
- REFRESH the browser (Cmd+Shift+R for hard refresh)
