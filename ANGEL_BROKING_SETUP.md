# Quick Setup Guide - Angel Broking Integration

## 🚀 5-Minute Setup

### Step 1: Get Angel Broking API Credentials (10 minutes)

1. **Login to SmartAPI Portal**
   - Go to: https://smartapi.angelbroking.com/
   - Login with your Angel Broking credentials

2. **Create API App**
   - Click "My Profile" → "My API"
   - Click "Create New App"
   - App Name: "NSE Trading Assistant"
   - Redirect URL: `http://localhost`
   - Submit and note your **API Key**

3. **Setup TOTP (Important!)**
   - Open Angel Broking mobile app
   - Go to: Settings → Security → TOTP
   - Enable TOTP
   - **Save the secret key** (alphanumeric string like "JBSWY3DPEHPK3PXP")
   - This is your TOTP_TOKEN (NOT the 6-digit code!)

4. **Collect Your Credentials**
   ```
   API_KEY: [from SmartAPI dashboard]
   CLIENT_CODE: [your Angel Broking client ID, e.g., A12345]
   PASSWORD: [your trading PIN]
   TOTP_TOKEN: [secret key from TOTP setup]
   ```

---

### Step 2: Install Dependencies (2 minutes)

```bash
# Activate virtual environment
source .venv/bin/activate

# Install new packages
pip install smartapi-python==1.4.8 pyotp==2.9.0 logzero==1.7.0 python-dotenv==1.0.0
```

---

### Step 3: Configure Credentials (1 minute)

```bash
# Copy example file
cp .env.example .env

# Edit with your credentials
nano .env  # or use any text editor
```

**Your .env file:**
```bash
ANGEL_API_KEY=your_api_key_here
ANGEL_CLIENT_CODE=A12345
ANGEL_PASSWORD=your_pin
ANGEL_TOTP_TOKEN=JBSWY3DPEHPK3PXP

DRY_RUN=true
DEFAULT_PRODUCT_TYPE=INTRADAY
```

---

### Step 4: Test Authentication (1 minute)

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
    print('✅ SUCCESS! Authentication working!')
    profile = broker.get_profile()
    print(f'Account: {profile.get(\"name\")}')
    funds = broker.get_funds()
    print(f'Funds: ₹{funds.get(\"availablecash\", 0):,.2f}')
    broker.logout()
else:
    print('❌ FAILED! Check your credentials')
"
```

**Expected Output:**
```
✅ SUCCESS! Authentication working!
Account: Your Name
Funds: ₹50,000.00
```

---

### Step 5: Test Dry Run (1 minute)

```bash
# Test with paper trading (no real orders)
python3 trade_live.py --dry-run --max-orders 3 --min-confidence 0.75
```

**Expected Output:**
```
🔵 MODE: DRY RUN (No real orders will be placed)
✅ Authentication successful!
📊 Generating trading signals...
✅ Generated 15 signals
📋 Filtered to 3 high-confidence signals:

1. RELIANCE | trend_breakout | BUY
   Entry: ₹1,285.50 | SL: ₹1,275.00 | Target: ₹1,310.00
   
🔵 DRY RUN: Would place order for RELIANCE
   BUY 100 @ ₹1,285.50
   SL: ₹1,275.00 | Target: ₹1,310.00

✅ Execution complete!
```

---

## ✅ You're Ready!

### What You Can Do Now:

1. **Paper Trade** (Recommended for 2-4 weeks)
   ```bash
   python3 trade_live.py --dry-run --max-orders 5
   ```

2. **Check Positions**
   ```bash
   curl http://127.0.0.1:8000/broker/positions
   ```

3. **Get Signals**
   ```bash
   curl http://127.0.0.1:8000/signals
   ```

4. **When Ready for Live Trading**
   ```bash
   # Edit .env: Set DRY_RUN=false
   python3 trade_live.py --max-orders 3 --min-confidence 0.80
   ```

---

## 🆘 Troubleshooting

### Error: "Invalid Token"
- Check TOTP_TOKEN is the secret key (not 6-digit code)
- Regenerate TOTP in Angel Broking app

### Error: "Authentication Failed"
- Verify API_KEY is correct
- Check CLIENT_CODE format (e.g., A12345)
- Ensure PASSWORD is your trading PIN

### Error: "Module not found"
- Run: `pip install -r requirements.txt`

### Error: "Symbol token not found"
- This is expected - symbol mapping needs to be implemented
- See BROKER_INTEGRATION_GUIDE.md for details

---

## 📚 Next Steps

1. **Read Full Guide**: `BROKER_INTEGRATION_GUIDE.md`
2. **Understand Strategies**: `STRATEGY_GUIDE.md`
3. **Review Backtest**: `BACKTEST_RESULTS.md`
4. **Paper Trade**: Test for 2-4 weeks minimum
5. **Start Small**: Begin with 1-2 orders when going live
6. **Monitor Closely**: Watch your positions actively

---

## ⚠️ Important Reminders

- ✅ Always test with dry-run first
- ✅ Start with small position sizes
- ✅ Never risk more than 1-2% per trade
- ✅ Use stop losses always
- ✅ Monitor positions actively
- ✅ Have manual trading access ready
- ✅ Keep .env file secure (never commit to git)

---

## 🔗 Useful Links

- **Angel Broking SmartAPI**: https://smartapi.angelbroking.com/
- **API Documentation**: https://smartapi.angelbroking.com/docs
- **GitHub Repo**: https://github.com/angel-one/smartapi-python
- **Support Forum**: https://smartapi.angelone.in/smartapi/forum

---

**Need Help?** See `BROKER_INTEGRATION_GUIDE.md` for detailed troubleshooting and advanced usage.

**Ready to Trade?** Remember: Test thoroughly, start small, and never risk money you can't afford to lose!
