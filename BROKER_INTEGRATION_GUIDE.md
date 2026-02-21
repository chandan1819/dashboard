# Angel Broking Integration Guide

## 🚀 Complete Guide to Live Trading with Angel Broking

This guide will help you integrate your NSE Trading Assistant with Angel Broking for automated order execution.

---

## ⚠️ IMPORTANT WARNINGS

### Before You Start

1. **Paper Trade First**: Always test with paper trading (dry-run mode) for at least 2-4 weeks
2. **Start Small**: Begin with small position sizes when going live
3. **Risk Management**: Never risk more than 1-2% per trade
4. **Monitor Closely**: Watch your positions actively, especially initially
5. **Have Stop Losses**: Always use stop losses - no exceptions!
6. **Understand the Code**: Review the integration code before using
7. **Test Authentication**: Test authentication separately before live trading
8. **Check Funds**: Ensure sufficient funds in your account
9. **Market Hours**: Only trade during market hours (9:15 AM - 3:30 PM IST)
10. **Backup Plan**: Have manual trading access ready in case of issues

---

## 📋 Prerequisites

### 1. Angel Broking Account Requirements

You need:
- ✅ Active Angel Broking trading account
- ✅ Demat account activated
- ✅ Trading enabled for NSE Equity
- ✅ Sufficient funds in your account
- ✅ Mobile app installed and configured

### 2. API Access Setup

**Step 1: Get API Credentials**

1. Login to [Angel Broking SmartAPI](https://smartapi.angelbroking.com/)
2. Go to "My Profile" → "My API"
3. Click "Create New App"
4. Fill in details:
   - App Name: "NSE Trading Assistant"
   - Redirect URL: http://localhost (for testing)
5. Note down your **API Key**

**Step 2: Get TOTP Token**

1. Open Angel Broking mobile app
2. Go to Settings → Security
3. Enable "TOTP" (Time-based One-Time Password)
4. Scan QR code with authenticator app
5. **Important**: Save the secret key (alphanumeric string)
   - This is your TOTP_TOKEN
   - You'll need this for API authentication

**Step 3: Note Your Credentials**

You'll need:
- `API_KEY`: From SmartAPI dashboard
- `CLIENT_CODE`: Your Angel Broking client ID (e.g., A12345)
- `PASSWORD`: Your trading PIN/password
- `TOTP_TOKEN`: Secret key from TOTP setup

---

## 🔧 Installation

### 1. Install Dependencies

```bash
# Activate virtual environment
source .venv/bin/activate

# Install new dependencies
pip install smartapi-python==1.4.8 pyotp==2.9.0 logzero==1.7.0 python-dotenv==1.0.0

# Or install all from requirements.txt
pip install -r requirements.txt
```

### 2. Configure Credentials

```bash
# Copy example environment file
cp .env.example .env

# Edit .env file with your credentials
nano .env  # or use any text editor
```

**Your .env file should look like:**

```bash
# Angel Broking API Configuration
ANGEL_API_KEY=your_actual_api_key_here
ANGEL_CLIENT_CODE=A12345
ANGEL_PASSWORD=your_trading_pin
ANGEL_TOTP_TOKEN=JBSWY3DPEHPK3PXP  # Your actual TOTP secret

# Trading Mode
DRY_RUN=true  # Set to false for live trading

# Default Settings
DEFAULT_PRODUCT_TYPE=INTRADAY
AUTO_TRADE_ENABLED=false
MAX_ORDERS_PER_DAY=10
MIN_CONFIDENCE_THRESHOLD=0.75
```

**⚠️ SECURITY**: Never commit .env file to git! It's already in .gitignore.

---

## 🧪 Testing Authentication

### Test 1: Basic Authentication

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
    profile = broker.get_profile()
    print(f'Account: {profile.get(\"name\")}')
    broker.logout()
else:
    print('❌ Authentication failed!')
"
```

### Test 2: Get Account Info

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
    # Get funds
    funds = broker.get_funds()
    print(f'Available Funds: ₹{funds.get(\"availablecash\", 0):,.2f}')
    
    # Get positions
    positions = broker.get_positions()
    print(f'Open Positions: {len(positions) if positions else 0}')
    
    broker.logout()
"
```

---

## 🎯 Usage Methods

### Method 1: CLI Script (Recommended for Beginners)

**Dry Run (Paper Trading):**

```bash
# Test with dry run (no real orders)
python3 trade_live.py --dry-run --max-orders 5 --min-confidence 0.75
```

**Live Trading:**

```bash
# CAUTION: This places real orders!
python3 trade_live.py --max-orders 3 --min-confidence 0.80 --product-type INTRADAY
```

**With Bracket Orders (SL + Target):**

```bash
python3 trade_live.py --use-bracket --max-orders 5 --min-confidence 0.75
```

**CLI Parameters:**

| Parameter | Description | Default |
|-----------|-------------|---------|
| `--dry-run` | Paper trading mode | True |
| `--max-orders` | Max orders to place | 5 |
| `--min-confidence` | Min confidence (0-1) | 0.75 |
| `--product-type` | INTRADAY/DELIVERY/MARGIN | INTRADAY |
| `--use-bracket` | Use bracket orders | False |

### Method 2: API Endpoints

**Start Server:**

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**1. Authenticate:**

```bash
curl -X POST http://127.0.0.1:8000/broker/auth \
  -H "Content-Type: application/json" \
  -d '{
    "api_key": "your_api_key",
    "client_code": "your_client_code",
    "password": "your_password",
    "totp_token": "your_totp_token"
  }'
```

**2. Get Profile:**

```bash
curl http://127.0.0.1:8000/broker/profile
```

**3. Get Positions:**

```bash
curl http://127.0.0.1:8000/broker/positions
```

**4. Get Funds:**

```bash
curl http://127.0.0.1:8000/broker/funds
```

**5. Execute Signals:**

```bash
curl -X POST http://127.0.0.1:8000/broker/execute \
  -H "Content-Type: application/json" \
  -d '{
    "max_orders": 5,
    "min_confidence": 0.75,
    "product_type": "INTRADAY",
    "dry_run": true
  }'
```

**6. Logout:**

```bash
curl -X POST http://127.0.0.1:8000/broker/logout
```

### Method 3: Python Script (Advanced)

```python
from app.brokers.angel_broker import AngelBroker, AngelBrokerConfig, AutoTrader
from app.services.signal_engine import generate_signals
from app.core.schemas import ScanRequest
import os
from dotenv import load_dotenv

load_dotenv()

# Configure broker
config = AngelBrokerConfig(
    api_key=os.getenv('ANGEL_API_KEY'),
    client_code=os.getenv('ANGEL_CLIENT_CODE'),
    password=os.getenv('ANGEL_PASSWORD'),
    totp_token=os.getenv('ANGEL_TOTP_TOKEN'),
)

# Authenticate
broker = AngelBroker(config)
if not broker.authenticate():
    print("Authentication failed!")
    exit(1)

# Generate signals
scan_request = ScanRequest(
    capital=100000,
    risk_per_trade_pct=1.0,
    min_rr=1.8,
    top_n=10,
    data_mode="live",
)
signals = generate_signals(scan_request)

# Execute signals
trader = AutoTrader(broker, dry_run=True)  # Set False for live
order_ids = trader.execute_signals(
    signals,
    max_orders=5,
    min_confidence=0.75,
    product_type="INTRADAY",
)

print(f"Placed {len(order_ids)} orders")

# Logout
broker.logout()
```

---

## 📊 Order Types

### 1. Regular Order (Market/Limit)

```python
order_id = broker.place_order(
    signal=signal,
    product_type="INTRADAY",  # or DELIVERY, MARGIN
    order_type="LIMIT",       # or MARKET
)
```

### 2. Bracket Order (with SL and Target)

```python
order_id = broker.place_bracket_order(
    signal=signal,
    product_type="INTRADAY",
)
```

**Bracket Order Benefits:**
- Automatic stop loss
- Automatic target
- Better risk management
- No manual intervention needed

---

## 🛡️ Risk Management Features

### Built-in Safety Features

1. **Position Sizing**: Automatically calculated based on stop loss
2. **Risk Per Trade**: Limited to configured percentage (default 1%)
3. **Max Orders**: Configurable limit on simultaneous orders
4. **Confidence Filter**: Only high-confidence signals executed
5. **Dry Run Mode**: Test without real money
6. **Stop Loss**: Always included in orders
7. **Target Price**: Profit-taking automated

### Recommended Settings

**Conservative (Beginner):**
```python
max_orders = 3
min_confidence = 0.80
risk_per_trade = 0.5%
product_type = "INTRADAY"
```

**Moderate (Intermediate):**
```python
max_orders = 5
min_confidence = 0.75
risk_per_trade = 1.0%
product_type = "INTRADAY"
```

**Aggressive (Advanced):**
```python
max_orders = 10
min_confidence = 0.70
risk_per_trade = 1.5%
product_type = "MARGIN"
```

---

## 🔍 Monitoring & Management

### Check Order Status

```python
# Get all orders
orders = broker.get_order_book()
for order in orders:
    print(f"{order['tradingsymbol']}: {order['status']}")
```

### Check Positions

```python
# Get open positions
positions = broker.get_positions()
for pos in positions['net']:
    print(f"{pos['tradingsymbol']}: P&L = ₹{pos['pnl']}")
```

### Modify Order

```python
broker.modify_order(
    order_id="123456",
    quantity=50,
    price=1500.00,
)
```

### Cancel Order

```python
broker.cancel_order(order_id="123456")
```

---

## ⚠️ Common Issues & Solutions

### Issue 1: Authentication Failed

**Symptoms:**
- "Invalid Token" error
- "Authentication failed" message

**Solutions:**
1. Check TOTP token is correct (alphanumeric string, not the 6-digit code)
2. Verify API key is active on SmartAPI dashboard
3. Ensure client code and password are correct
4. Check if account is migrated to new Angel Broking server
5. Try regenerating TOTP in mobile app

### Issue 2: Order Placement Failed

**Symptoms:**
- "Order placement failed" error
- "Insufficient funds" error

**Solutions:**
1. Check available funds: `broker.get_funds()`
2. Verify symbol token is correct
3. Ensure market is open (9:15 AM - 3:30 PM IST)
4. Check if stock is tradeable (not in ban list)
5. Verify order parameters (price, quantity, etc.)

### Issue 3: Symbol Token Not Found

**Symptoms:**
- "Symbol token not found" error

**Solutions:**
1. Download instrument master file from Angel Broking
2. Update `_get_symbol_token()` method with correct mappings
3. Use correct symbol format (e.g., "RELIANCE" not "RELIANCE.NS")

### Issue 4: Session Expired

**Symptoms:**
- "Session expired" error after some time

**Solutions:**
1. Re-authenticate: `broker.authenticate()`
2. Use refresh token to generate new session
3. Implement automatic re-authentication in production

---

## 📝 Best Practices

### 1. Testing Workflow

```
1. Test authentication separately
2. Run dry-run mode for 1 week
3. Place 1-2 manual orders to verify
4. Start with 1-2 automated orders
5. Gradually increase to 5-10 orders
6. Monitor closely for first month
```

### 2. Daily Routine

```
Morning (9:00 AM):
- Authenticate with broker
- Check available funds
- Review existing positions
- Generate signals
- Review signals manually
- Execute top 3-5 signals

During Market:
- Monitor positions
- Check P&L
- Adjust stop losses if needed

End of Day (3:30 PM):
- Square off intraday positions (if any)
- Review day's performance
- Update trade journal
- Logout from broker
```

### 3. Risk Management Rules

1. ✅ Never risk more than 1-2% per trade
2. ✅ Max 5-10 positions at once
3. ✅ Always use stop losses
4. ✅ Take profits at targets
5. ✅ Review and adjust daily
6. ✅ Stop trading after 3 consecutive losses
7. ✅ Keep detailed trade log
8. ✅ Review weekly performance

---

## 🔐 Security Best Practices

### 1. Credential Security

- ✅ Never commit .env file to git
- ✅ Use strong, unique password
- ✅ Enable 2FA on Angel Broking account
- ✅ Rotate API keys periodically
- ✅ Don't share credentials
- ✅ Use environment variables, not hardcoded values

### 2. System Security

- ✅ Run on secure, private network
- ✅ Keep system updated
- ✅ Use antivirus software
- ✅ Monitor for unauthorized access
- ✅ Backup configuration regularly

### 3. Trading Security

- ✅ Start with paper trading
- ✅ Use dry-run mode extensively
- ✅ Test with small amounts first
- ✅ Monitor positions actively
- ✅ Have manual override ready
- ✅ Set daily loss limits

---

## 📚 Additional Resources

### Angel Broking Documentation
- SmartAPI Docs: https://smartapi.angelbroking.com/docs
- GitHub Repo: https://github.com/angel-one/smartapi-python
- Forum: https://smartapi.angelone.in/smartapi/forum

### Our Documentation
- Strategy Guide: `STRATEGY_GUIDE.md`
- Backtest Results: `BACKTEST_RESULTS.md`
- Quick Reference: `QUICK_REFERENCE.md`
- Complete Guide: `COMPLETE_GUIDE.md`

---

## 🆘 Support & Troubleshooting

### Getting Help

1. Check this guide first
2. Review Angel Broking documentation
3. Check SmartAPI forum
4. Review code comments
5. Test with dry-run mode

### Reporting Issues

When reporting issues, include:
- Error message (full text)
- Steps to reproduce
- Your configuration (without credentials!)
- Logs (if available)
- Angel Broking account type

---

## ⚖️ Legal Disclaimer

**IMPORTANT LEGAL NOTICE:**

1. **No Guarantee**: This software is provided "as is" without any guarantees
2. **Trading Risk**: Trading involves substantial risk of loss
3. **Your Responsibility**: You are solely responsible for your trading decisions
4. **No Financial Advice**: This is not financial advice
5. **Test Thoroughly**: Always test extensively before live trading
6. **Monitor Actively**: Never leave automated trading unmonitored
7. **Compliance**: Ensure compliance with all applicable regulations
8. **Broker Terms**: Follow Angel Broking's terms of service

**By using this integration, you acknowledge:**
- You understand the risks involved in automated trading
- You have tested the system thoroughly
- You will monitor your positions actively
- You accept full responsibility for any losses
- You will not hold the developers liable for any issues

---

## 📞 Emergency Procedures

### If Something Goes Wrong

**Immediate Actions:**

1. **Stop the System**
   ```bash
   # Kill the process
   pkill -f trade_live.py
   # Or Ctrl+C if running in terminal
   ```

2. **Check Positions**
   - Login to Angel Broking web/app
   - Review open positions
   - Check order book

3. **Square Off Manually**
   - Use Angel Broking app/web
   - Exit all positions if needed
   - Cancel pending orders

4. **Logout from API**
   ```python
   broker.logout()
   ```

5. **Review Logs**
   - Check `server.log`
   - Review error messages
   - Identify root cause

6. **Contact Support**
   - Angel Broking: 1800-123-1234
   - Email: support@angelbroking.com

---

## ✅ Pre-Launch Checklist

Before going live, ensure:

- [ ] Tested authentication successfully
- [ ] Verified account has sufficient funds
- [ ] Tested with dry-run mode for 2+ weeks
- [ ] Reviewed and understood all code
- [ ] Set appropriate risk limits
- [ ] Configured stop losses
- [ ] Tested during market hours
- [ ] Have manual trading access ready
- [ ] Know how to stop the system
- [ ] Have emergency contact numbers
- [ ] Backed up configuration
- [ ] Read all documentation
- [ ] Understand the risks
- [ ] Ready to monitor actively

---

**Remember: Start small, test thoroughly, and never risk money you can't afford to lose!**

*Last Updated: February 20, 2026*  
*Version: 0.3.0*  
*NSE Trading Assistant with Angel Broking Integration*
