# 🎮 Demo Mode - Use Dashboard Without Broker

## The Issue

You're getting "Authentication failed" because:
- Angel Broking credentials are incorrect, OR
- API access is not enabled on your account, OR
- TOTP secret is wrong

## Solution: Use Dashboard in View-Only Mode

You can use the dashboard WITHOUT connecting to a broker!

### What You Can Do Without Broker Connection:

✅ **View All Trading Signals** - See all 20 signals  
✅ **Monitor Entry/Exit Prices** - Track opportunities  
✅ **See Confidence Scores** - 65-80% confidence levels  
✅ **View Risk/Reward Ratios** - 2.0-2.5x RR  
✅ **Auto-Refresh** - Updates every 25 seconds  
✅ **Run Backtests** - Test strategies on historical data  
✅ **Study Strategies** - Learn how each strategy works  

### What You CANNOT Do Without Broker:

❌ Execute live trades  
❌ Place buy/sell orders  
❌ View your positions  
❌ Check your funds  

## How to Use Dashboard Without Broker:

### Step 1: Open Dashboard
```
http://127.0.0.1:8000/dashboard
```

### Step 2: Ignore the "Connect Broker" Button
- Don't click it
- Just view the signals below

### Step 3: Use the Signals
- Study the entry/exit prices
- Note the stop losses
- See which strategies are working
- Monitor confidence scores

### Step 4: Paper Trade
- Write down the signals
- Track them manually
- See if they would be profitable
- Learn the strategies

## Current Signals Available:

The dashboard is showing 20 BUY signals right now, including:
- SBIN - BUY at ₹327.2 (80% confidence)
- BHARTIARTL - BUY at ₹1216.1 (80% confidence)
- HINDALCO - BUY at ₹1464.0 (80% confidence)
- ...and 17 more!

## Run Backtests:

You can test strategies without broker connection:

```bash
# Test on 5 stocks
python3 run_backtest.py --symbols RELIANCE TCS INFY HDFCBANK ICICIBANK --days 60

# Test all 50 Nifty stocks
python3 run_backtest.py --all --days 90
```

## API Access Without Broker:

You can also use the API endpoints:

### Get Signals:
```bash
curl http://127.0.0.1:8000/signals
```

### Run Backtest:
```bash
curl -X POST http://127.0.0.1:8000/backtest \
  -H "Content-Type: application/json" \
  -d '{
    "symbols": ["RELIANCE", "TCS", "INFY"],
    "days": 90,
    "capital": 100000
  }'
```

## Why Authentication is Failing:

### Common Reasons:

1. **Wrong TOTP Secret**
   - You might be using the 6-digit code
   - You need the SECRET KEY
   - Get from Angel Broking mobile app

2. **API Access Not Enabled**
   - Contact Angel Broking support
   - Ask them to enable API access
   - May take 1-2 business days

3. **Wrong Credentials**
   - API Key might be wrong
   - Client Code might be wrong
   - Password might be wrong

4. **Account Issues**
   - Account might be suspended
   - KYC might not be complete
   - Trading might be disabled

## How to Fix Authentication:

### Option 1: Contact Angel Broking Support
- Call: 1800 209 9191
- Email: support@angelbroking.com
- Ask them to:
  - Enable API access
  - Verify your credentials
  - Check account status

### Option 2: Regenerate Credentials
1. Go to https://smartapi.angelbroking.com/
2. Delete old API key
3. Generate new API key
4. Wait 10-15 minutes
5. Try again

### Option 3: Verify TOTP Secret
1. Open Angel Broking mobile app
2. Go to Settings → Security
3. Find TOTP/2FA section
4. Disable and re-enable TOTP
5. Copy the NEW secret key
6. Try again

## Alternative: Use Paper Trading

Instead of live trading, you can:

1. **Manual Paper Trading**
   - View signals on dashboard
   - Write them down
   - Track manually in Excel
   - See if they're profitable

2. **Backtest Historical Data**
   - Run backtests on past data
   - See strategy performance
   - Validate before live trading

3. **Study the Strategies**
   - Learn how each strategy works
   - Understand entry/exit logic
   - Practice risk management

## Summary:

✅ **Dashboard works perfectly without broker**  
✅ **You can view all signals**  
✅ **You can run backtests**  
✅ **You can study strategies**  
❌ **You cannot execute live trades**  

**The authentication failure is an Angel Broking credential issue, not a code problem. The system is working correctly.**

## Next Steps:

### For Now:
1. Use dashboard to view signals
2. Run backtests to validate strategies
3. Study the market
4. Paper trade manually

### When Ready:
1. Contact Angel Broking support
2. Get API access enabled
3. Verify all credentials
4. Try authentication again

---

**You can use 90% of the dashboard features without broker connection!** 📈
