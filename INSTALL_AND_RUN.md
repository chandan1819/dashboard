# 🚀 Quick Install & Run Guide

## Current Issue
The dashboard is showing an error because broker packages are not installed in your virtual environment.

## ✅ Solution (3 Simple Steps)

### Step 1: Install Missing Packages

Open your terminal and run these commands one by one:

```bash
cd /Users/aadityasinha/code/Dashboard/dashboard
source .venv/bin/activate
pip install smartapi-python==1.4.8
pip install pyotp==2.9.0
pip install logzero==1.7.0
pip install python-dotenv==1.0.0
```

**OR** install all at once from requirements.txt:

```bash
cd /Users/aadityasinha/code/Dashboard/dashboard
source .venv/bin/activate
pip install -r requirements.txt
```

Wait for installation to complete (30-60 seconds).

### Step 2: Start the Server

```bash
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Wait for this message:
```
INFO:     Application startup complete.
```

### Step 3: Open Dashboard

Open your browser and go to:
```
http://127.0.0.1:8000/dashboard
```

The error should be gone! You can now:
- Click "🔐 Connect Broker" to authenticate
- Execute trades from the dashboard

---

## 🎯 One-Command Solution

If you want to do everything in one command:

```bash
cd /Users/aadityasinha/code/Dashboard/dashboard && source .venv/bin/activate && pip install -r requirements.txt && python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Then open: http://127.0.0.1:8000/dashboard

---

## ✅ Verify Installation

To check if packages are installed correctly:

```bash
source .venv/bin/activate
pip list | grep -E "smartapi|pyotp|logzero|python-dotenv"
```

You should see:
```
logzero                1.7.0
pyotp                  2.9.0
python-dotenv          1.0.0
smartapi-python        1.4.8
```

---

## 🎉 What You'll Be Able to Do

Once the packages are installed and server is running:

✅ Connect to Angel Broking from dashboard
✅ See live trading signals
✅ Execute BUY/SELL orders with one click
✅ Configure order types (Market, Limit, Bracket)
✅ Use Auto Trade for batch execution
✅ Test with Dry Run mode before real trading

---

## 📋 Dashboard Features

After connecting broker:

1. **View Signals** - See all 50 Nifty stocks with trading signals
2. **Buy/Sell Buttons** - Execute trades directly from table
3. **Order Configuration** - Choose product type, order type, bracket orders
4. **Dry Run Mode** - Test without real money
5. **Auto Trade** - Execute multiple signals at once
6. **Real-time Status** - See order confirmations instantly

---

## ⚠️ Before Trading

1. **Create .env file** with your Angel Broking credentials:
   ```bash
   cp .env.example .env
   nano .env  # or use any text editor
   ```

2. **Add your credentials**:
   ```
   ANGEL_API_KEY=your_api_key
   ANGEL_CLIENT_CODE=your_client_code
   ANGEL_PASSWORD=your_password
   ANGEL_TOTP_TOKEN=your_totp_secret
   ```

3. **Test with Dry Run** first before real trading!

---

## 🔧 Troubleshooting

### Error: "pip: command not found"
```bash
python3 -m pip install -r requirements.txt
```

### Error: "No module named 'smartapi'"
Make sure virtual environment is activated:
```bash
source .venv/bin/activate
which python3  # Should show: .venv/bin/python3
```

### Server won't start
Check if port 8000 is already in use:
```bash
lsof -ti:8000 | xargs kill -9  # Kill existing process
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Dashboard shows old error after installation
1. Stop server (Ctrl+C)
2. Restart server
3. Hard refresh browser (Cmd+Shift+R on Mac)

---

## 📞 Need Help?

Check these files for more details:
- `FIX_BROKER_ERROR.md` - Detailed fix instructions
- `DASHBOARD_TRADING_GUIDE.md` - Complete dashboard guide
- `ANGEL_BROKING_SETUP.md` - Broker setup guide
- `TROUBLESHOOTING.md` - Common issues and solutions

---

## 🚀 Quick Start Summary

```bash
# 1. Install packages
cd /Users/aadityasinha/code/Dashboard/dashboard
source .venv/bin/activate
pip install -r requirements.txt

# 2. Start server
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 3. Open browser
# Go to: http://127.0.0.1:8000/dashboard

# 4. Connect broker and start trading!
```

**That's it! You're ready to trade.** 🎯
