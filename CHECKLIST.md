# ✅ Trading System Setup Checklist

## Current Status

### ✅ Completed
- [x] Project setup and virtual environment
- [x] All dependencies in requirements.txt
- [x] 6 advanced trading strategies implemented
- [x] All 50 Nifty stocks added
- [x] Backtesting engine created
- [x] Angel Broking integration coded
- [x] Interactive dashboard built
- [x] API endpoints working
- [x] Documentation created
- [x] Safety features (Dry Run, confirmations)

### ❌ Pending (Your Action Required)

- [ ] Install broker packages
- [ ] Start server
- [ ] Test dashboard
- [ ] Create .env file
- [ ] Add broker credentials
- [ ] Test with Dry Run
- [ ] Start live trading

---

## Step-by-Step Checklist

### Phase 1: Installation (5 minutes)

- [ ] Open Terminal
- [ ] Navigate to project folder
  ```bash
  cd /Users/aadityasinha/code/Dashboard/dashboard
  ```
- [ ] Activate virtual environment
  ```bash
  source .venv/bin/activate
  ```
- [ ] Install all packages
  ```bash
  pip install -r requirements.txt
  ```
- [ ] Verify installation
  ```bash
  pip list | grep -E "smartapi|pyotp|logzero|python-dotenv"
  ```
  Should show all 4 packages installed

### Phase 2: Start Server (1 minute)

- [ ] Start uvicorn server
  ```bash
  python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
  ```
- [ ] Wait for "Application startup complete"
- [ ] Keep terminal open (don't close it)

### Phase 3: Test Dashboard (2 minutes)

- [ ] Open browser
- [ ] Go to: http://127.0.0.1:8000/dashboard
- [ ] Verify dashboard loads
- [ ] Check signals table shows data
- [ ] Verify no error message appears
- [ ] Click "Connect Broker" button
- [ ] Verify modal opens (no error)

### Phase 4: Broker Setup (5 minutes)

- [ ] Create .env file
  ```bash
  cp .env.example .env
  ```
- [ ] Open .env in text editor
  ```bash
  nano .env
  # or use any text editor
  ```
- [ ] Add your Angel Broking credentials:
  - [ ] ANGEL_API_KEY
  - [ ] ANGEL_CLIENT_CODE
  - [ ] ANGEL_PASSWORD
  - [ ] ANGEL_TOTP_TOKEN
- [ ] Save .env file
- [ ] Restart server (Ctrl+C, then start again)

### Phase 5: Test Trading (5 minutes)

- [ ] Refresh dashboard
- [ ] Click "Connect Broker"
- [ ] Enter credentials from .env
- [ ] Click "Connect"
- [ ] Verify "Connected successfully" message
- [ ] Find a signal with high confidence
- [ ] Click "Buy" or "Sell" button
- [ ] Check "Dry Run" checkbox
- [ ] Configure order settings
- [ ] Click "Execute Trade"
- [ ] Verify order confirmation
- [ ] Check no real money was used

### Phase 6: Live Trading (When Ready)

- [ ] Review all test trades
- [ ] Understand each strategy
- [ ] Read DASHBOARD_TRADING_GUIDE.md
- [ ] Start with small position sizes
- [ ] Uncheck "Dry Run" for real trades
- [ ] Monitor trades actively
- [ ] Use stop losses always

---

## Verification Tests

### Test 1: Server Health
```bash
curl http://127.0.0.1:8000/health
```
Expected: `{"status":"ok"}`

### Test 2: Signals API
```bash
curl http://127.0.0.1:8000/signals
```
Expected: JSON with signals array

### Test 3: Dashboard
Open: http://127.0.0.1:8000/dashboard
Expected: Table with trading signals

### Test 4: Broker Connection
1. Click "Connect Broker"
2. Enter credentials
3. Click "Connect"
Expected: "Connected successfully"

---

## Troubleshooting Checklist

### If dashboard shows error:
- [ ] Check packages installed: `pip list`
- [ ] Restart server
- [ ] Hard refresh browser (Cmd+Shift+R)
- [ ] Check server.log for errors

### If broker connection fails:
- [ ] Verify .env file exists
- [ ] Check credentials are correct
- [ ] Verify TOTP token is valid
- [ ] Check internet connection
- [ ] Review ANGEL_BROKING_SETUP.md

### If trades don't execute:
- [ ] Verify broker is connected
- [ ] Check funds available
- [ ] Verify market is open
- [ ] Check symbol is tradeable
- [ ] Review error message

---

## Success Criteria

You'll know everything is working when:

✅ Server starts without errors
✅ Dashboard loads and shows signals
✅ No "Broker integration not available" error
✅ Broker connection succeeds
✅ Dry Run trades execute successfully
✅ Order confirmations appear
✅ You can see positions and orders

---

## Time Estimate

| Phase | Time |
|-------|------|
| Installation | 5 min |
| Start Server | 1 min |
| Test Dashboard | 2 min |
| Broker Setup | 5 min |
| Test Trading | 5 min |
| **Total** | **18 min** |

---

## Next Actions (Priority Order)

1. **NOW**: Install packages (`pip install -r requirements.txt`)
2. **NOW**: Start server
3. **NOW**: Test dashboard
4. **SOON**: Create .env file
5. **SOON**: Test with Dry Run
6. **LATER**: Live trading

---

## Quick Commands Reference

```bash
# Install
pip install -r requirements.txt

# Start
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Stop
Ctrl+C

# Check packages
pip list | grep smartapi

# View logs
tail -f server.log

# Test API
curl http://127.0.0.1:8000/health
```

---

## Files to Read Next

1. **START_TRADING_NOW.md** - Simple 3-step guide
2. **DASHBOARD_TRADING_GUIDE.md** - Dashboard features
3. **ANGEL_BROKING_SETUP.md** - Broker credentials
4. **TROUBLESHOOTING.md** - If issues occur

---

## You're Almost There!

Just 3 commands away from trading:

```bash
cd /Users/aadityasinha/code/Dashboard/dashboard
source .venv/bin/activate && pip install -r requirements.txt
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Let's get trading! 🚀**
