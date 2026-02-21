# 🚀 Start Dashboard - Quick Guide

## Option 1: Use the Startup Script (Easiest)

```bash
./start_trading_server.sh
```

This will:
- Check for existing servers and stop them
- Verify instrument cache
- Start the uvicorn server
- Show you the dashboard URL

## Option 2: Manual Start

```bash
.venv/bin/python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Step-by-Step Instructions

### 1. Open Terminal

Navigate to your project directory:
```bash
cd /Users/aadityasinha/code/Dashboard/dashboard
```

### 2. Start the Server

Run the startup script:
```bash
./start_trading_server.sh
```

You should see:
```
🚀 Starting NSE Trading Dashboard Server
✅ Cache working - RELIANCE token: 2885
📥 Loading instrument cache...
✅ Instrument cache ready
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 3. Open Dashboard in Browser

Open your web browser and go to:
```
http://localhost:8000/dashboard
```

### 4. Connect to Broker

1. Click **"🔐 Connect Broker"** button
2. Enter your credentials:
   - **API Key**: `RxpKLJqx`
   - **Client Code**: `C206498`
   - **Password**: `1819`
   - **TOTP Token**: `[6-digit code from your authenticator app]`
3. Click **"Connect"**

⚠️ **Important**: Use the 6-digit code from your Google Authenticator app, NOT the API Secret!

### 5. Start Trading!

Once connected, you'll see:
- ✅ Green "Connected" status
- 📊 Trading signals table
- 📈 Broker account data (positions, orders, funds)
- 📋 Order book
- 💰 Available funds

## Troubleshooting

### Port Already in Use

If you see "Address already in use" error:

```bash
# Find and kill the process
lsof -ti:8000 | xargs kill

# Then start again
./start_trading_server.sh
```

### Server Won't Start

Check if virtual environment is activated:
```bash
# Should show path to .venv
which python3

# If not, the script handles it automatically
./start_trading_server.sh
```

### Can't Access Dashboard

Make sure you're using the correct URL:
- ✅ `http://localhost:8000/dashboard`
- ❌ `http://localhost:8000` (this won't work)

### Authentication Fails

Read the authentication guide:
```bash
cat AUTHENTICATION_FIX.txt
```

Key points:
- Use 6-digit TOTP code from authenticator app
- Code changes every 30 seconds
- Don't use the API Secret (UUID) as TOTP

## Quick Commands

### Start Server
```bash
./start_trading_server.sh
```

### Stop Server
```bash
# Press Ctrl+C in the terminal where server is running
# Or kill the process:
lsof -ti:8000 | xargs kill
```

### Check Server Status
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status":"ok"}
```

### Test Symbols
```bash
.venv/bin/python3 test_angel_symbols.py
```

### Test Authentication
```bash
.venv/bin/python3 test_with_totp_code.py
```

## What You'll See

### Dashboard Layout

```
┌─────────────────────────────────────────────┐
│ 📈 Live Trading Dashboard                   │
│ Last fetch: [timestamp]                     │
├─────────────────────────────────────────────┤
│ 🔐 Broker Status                            │
│ ● Not Connected                             │
│ [Connect Broker] [Refresh] [Auto Trade]     │
├─────────────────────────────────────────────┤
│ Summary Cards                               │
│ [Total Signals] [Buy] [Sell] [Top 3]       │
├─────────────────────────────────────────────┤
│ 📊 Trading Signals Table                    │
│ [Symbol] [Strategy] [Direction] [Actions]   │
├─────────────────────────────────────────────┤
│ 📊 Broker Account Data (after connecting)   │
│ [Funds] [Positions] [Order Book]            │
└─────────────────────────────────────────────┘
```

## Features Available

### Before Connecting
- ✅ View trading signals
- ✅ See strategy recommendations
- ✅ Check signal confidence
- ❌ Cannot place orders
- ❌ Cannot see broker data

### After Connecting
- ✅ View trading signals
- ✅ Place Buy/Sell orders
- ✅ View positions with P&L
- ✅ View order book
- ✅ Check available funds
- ✅ Auto-trade multiple signals

## URLs Reference

| Page | URL |
|------|-----|
| Dashboard | http://localhost:8000/dashboard |
| API Docs | http://localhost:8000/docs |
| Health Check | http://localhost:8000/health |
| Signals API | http://localhost:8000/signals |
| Nifty 50 Symbols | http://localhost:8000/symbols/nifty50 |

## Next Steps

1. ✅ Start server: `./start_trading_server.sh`
2. ✅ Open browser: http://localhost:8000/dashboard
3. ✅ Get TOTP code from authenticator app
4. ✅ Connect to broker
5. ✅ View signals and broker data
6. ✅ Place orders (test with dry run first!)

## Important Notes

### TOTP Authentication
- ⏱️ TOTP code changes every 30 seconds
- 📱 Get code from Google Authenticator app
- ❌ Don't use API Secret (UUID) as TOTP
- ✅ Use 6-digit code like: `123456`

### Trading Safety
- 🧪 Always test with "Dry Run" first
- 💰 Start with small quantities
- ⏰ Trade during market hours (9:15 AM - 3:30 PM IST)
- 📊 Use INTRADAY for testing (auto square-off)

### Symbols
- ✅ All symbols from Angel Broking API
- ✅ 50 Nifty stocks by default
- ✅ 2,495 total NSE symbols available
- ✅ Guaranteed tradeable

## Support Files

- `AUTHENTICATION_FIX.txt` - Fix authentication issues
- `SYMBOLS_FROM_ANGEL_BROKER.txt` - Symbol integration info
- `COMPLETE_SOLUTION.md` - Full documentation
- `ANGEL_SYMBOLS_INTEGRATION.md` - Symbol details

---

**Ready to start? Run this command:**

```bash
./start_trading_server.sh
```

Then open: http://localhost:8000/dashboard

🎉 Happy Trading!
