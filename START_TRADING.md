# 🚀 Start Trading - Quick Guide

## ✅ Everything is Ready!

All fixes have been applied. Orders will now appear in your Angel Broking account.

## Start the Server

```bash
./start_trading_server.sh
```

Or manually:
```bash
.venv/bin/python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Open Dashboard

Open in your browser:
```
http://localhost:8000/dashboard
```

## Connect to Broker

1. Click **"🔐 Connect Broker"** button
2. Enter your credentials:
   - **API Key**: RxpKLJqx
   - **Client Code**: C206498
   - **Password**: 1819
   - **TOTP Token**: 3df80cc7-8586-482d-a19e-7befb037383e
3. Click **"Connect"**
4. Wait for "✅ Successfully connected" message

## Place Your First Order

### Test with Dry Run (Recommended First)
1. Look at the signals table
2. Click **"📈 Buy"** or **"📉 Sell"** button on any signal
3. Review the order details
4. Keep **"Dry Run"** checkbox ✅ checked
5. Click **"🧪 Test Trade (Dry Run)"**
6. You'll see a confirmation - no real order placed

### Place Real Order
1. Click **"📈 Buy"** or **"📉 Sell"** button
2. Select **Product Type**:
   - **INTRADAY** (recommended for testing - auto square-off)
   - DELIVERY (hold overnight)
   - MARGIN (leverage trading)
3. Select **Order Type**:
   - **LIMIT** (at specified price)
   - MARKET (at current price)
4. ✅ Keep **"Use Bracket Order"** checked for auto SL & Target
5. ❌ Uncheck **"Dry Run"** checkbox
6. Click **"🔴 Execute LIVE Trade"**
7. Confirm the warning
8. Order placed! Check your Angel Broking account

## Auto Trade Multiple Signals

1. Ensure you're connected to broker
2. Click **"⚡ Auto Trade"** button
3. Configure:
   - **Max Orders**: How many orders to place (e.g., 5)
   - **Min Confidence**: Minimum confidence % (e.g., 75%)
   - **Product Type**: INTRADAY/DELIVERY/MARGIN
4. Test with **Dry Run** first
5. Then uncheck for live trading
6. Click **"Execute Auto Trade"**

## Verify Orders in Angel Broking

### Mobile App
1. Open Angel Broking app
2. Go to **Orders** tab
3. Your orders should be visible

### Web Platform
1. Login to https://trade.angelbroking.com
2. Check **Order Book**
3. Check **Positions**

## What's Fixed

✅ **Symbol Token Lookup**: All 50 Nifty stocks now have tokens
✅ **Order Placement**: Real orders now go to Angel Broking
✅ **Dashboard Integration**: Buy/Sell buttons work correctly
✅ **Error Handling**: Better error messages and logging
✅ **Instrument Cache**: 2,495 NSE stocks supported

## Test Results

```
✅ 50/50 Nifty symbols have tokens
✅ RELIANCE token: 2885
✅ TCS token: 11536
✅ INFY token: 1594
✅ All major stocks supported
```

## Safety Tips

⚠️ **Start with Dry Run**: Always test with dry run first
⚠️ **Use INTRADAY**: For testing, use INTRADAY product type (auto square-off)
⚠️ **Small Quantities**: Start with small position sizes
⚠️ **Market Hours**: Orders only execute during market hours (9:15 AM - 3:30 PM IST)
⚠️ **Check Funds**: Ensure sufficient balance in your account

## Troubleshooting

### "Not authenticated"
- Click "Connect Broker" again
- Verify credentials are correct

### "Symbol token not found"
```bash
.venv/bin/python3 -c "from app.utils.instrument_cache import refresh_cache; refresh_cache()"
```
Then restart server

### Orders not appearing
- Check if market is open
- Verify sufficient funds
- Check server logs for errors
- Ensure you unchecked "Dry Run"

## Support

If you encounter issues:
1. Check server logs in terminal
2. Check browser console (F12)
3. Verify authentication status
4. Test with dry run first

## Files Reference

- **Dashboard**: http://localhost:8000/dashboard
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Signals API**: http://localhost:8000/signals

## Next Steps

1. ✅ Start server: `./start_trading_server.sh`
2. ✅ Open dashboard: http://localhost:8000/dashboard
3. ✅ Connect broker
4. ✅ Test with dry run
5. ✅ Place real order
6. ✅ Verify in Angel Broking account

---

**You're all set! Happy trading! 📈**
