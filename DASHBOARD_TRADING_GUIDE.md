# Dashboard Trading Guide

## 🎯 Trade Directly from the Dashboard

Your NSE Trading Assistant now has an interactive dashboard where you can execute trades with just a few clicks!

---

## 🚀 Quick Start

### 1. Open Dashboard

```bash
# Make sure server is running
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Open in browser
http://127.0.0.1:8000/dashboard
```

### 2. Connect to Angel Broking

1. Click **"🔐 Connect Broker"** button
2. Enter your credentials:
   - API Key
   - Client Code
   - Password
   - TOTP Token
3. Click **"Connect"**
4. Status will change to **"Connected"** with green dot

### 3. Execute Trades

**Option A: Individual Trade**
1. Find a signal you like in the table
2. Click the **"📈 Buy"** or **"📉 Sell"** button
3. Configure trade settings:
   - Product Type (INTRADAY/DELIVERY/MARGIN)
   - Order Type (LIMIT/MARKET)
   - Use Bracket Order (recommended)
   - Dry Run mode (for testing)
4. Click **"Execute Trade"**

**Option B: Auto Trade Multiple Signals**
1. Click **"⚡ Auto Trade"** button
2. Set parameters:
   - Max Orders (e.g., 5)
   - Min Confidence (e.g., 75%)
   - Product Type
   - Dry Run mode
3. Click **"Execute Auto Trade"**

---

## 📊 Dashboard Features

### Status Bar
- **Broker Connection**: Shows if you're connected to Angel Broking
- **Account Info**: Displays your account name when connected
- **Quick Actions**: Connect, Refresh, Auto Trade buttons

### Summary Cards
- **Total Signals**: Number of signals generated
- **Buy Count**: Number of buy signals
- **Sell Count**: Number of sell signals
- **Top 3 Suggestions**: Quick view of best signals

### Signals Table
- **Symbol**: Stock ticker
- **Strategy**: Which strategy generated the signal
- **Direction**: BUY or SELL badge
- **Entry**: Entry price
- **SL**: Stop loss price
- **Target**: Target price
- **RR**: Risk-reward ratio
- **Conf**: Confidence score
- **Qty**: Position size (shares)
- **Note**: Strategy details with RSI
- **Actions**: Buy/Sell button for each signal

---

## 🛡️ Safety Features

### Built-in Protection

1. **Dry Run Mode** (Default: ON)
   - Test trades without real money
   - See exactly what would happen
   - Perfect for learning

2. **Confirmation Dialogs**
   - Live trades require confirmation
   - Prevents accidental orders
   - Shows trade details before execution

3. **Disabled Until Connected**
   - Trade buttons disabled until broker connected
   - Prevents errors
   - Clear visual feedback

4. **Trade Details Preview**
   - See all trade details before executing
   - Entry, SL, Target, RR, Confidence
   - Make informed decisions

---

## 📝 Step-by-Step Trading Workflow

### Morning Routine (9:00 AM)

**Step 1: Start System**
```bash
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Step 2: Open Dashboard**
- Navigate to: http://127.0.0.1:8000/dashboard
- Dashboard loads automatically
- Signals refresh every 25 seconds

**Step 3: Connect Broker**
- Click "🔐 Connect Broker"
- Enter credentials (from .env file)
- Wait for "Connected" status

**Step 4: Review Signals**
- Check total signals generated
- Review top 3 suggestions
- Scan the signals table
- Look for high confidence (>75%)
- Check risk-reward ratio (>2.0x)

**Step 5: Execute Trades**

**For Beginners (Dry Run):**
```
1. Click "📈 Buy" on a signal
2. Keep "Dry Run" checked
3. Click "Execute Trade"
4. See what would happen
5. No real money used
```

**For Live Trading:**
```
1. Click "📈 Buy" on a signal
2. Uncheck "Dry Run"
3. Review warning message
4. Confirm you want to proceed
5. Click "Execute LIVE Trade"
6. Order placed with Angel Broking
```

### During Market Hours

**Monitor Positions:**
- Signals refresh automatically every 25 seconds
- New opportunities appear in real-time
- Click "🔄 Refresh" for manual update

**Quick Auto Trade:**
```
1. Click "⚡ Auto Trade"
2. Set Max Orders: 3-5
3. Set Min Confidence: 75-80%
4. Keep Dry Run ON for testing
5. Click "Execute Auto Trade"
6. Review results
```

### End of Day (3:30 PM)

**Square Off Intraday Positions:**
- INTRADAY positions auto-square at 3:20 PM
- Check Angel Broking app for confirmation
- Review day's performance

**Logout:**
- Close dashboard
- Stop server (Ctrl+C)
- Review trade journal

---

## ⚙️ Configuration Options

### Product Types

**INTRADAY**
- Square off by 3:30 PM
- Lower margin requirements
- Best for day trading
- Recommended for beginners

**DELIVERY**
- Hold overnight
- Full payment required
- For swing trading
- Higher capital needed

**MARGIN**
- Leverage trading
- Higher risk
- For experienced traders
- Requires margin account

### Order Types

**LIMIT**
- Order at specified price
- May not execute immediately
- Better price control
- Recommended for most trades

**MARKET**
- Execute at current price
- Immediate execution
- Price may vary
- Use for urgent trades

### Bracket Orders

**Enabled (Recommended):**
- Automatic stop loss
- Automatic target
- Better risk management
- No manual intervention

**Disabled:**
- Manual management required
- More flexibility
- Higher risk
- For experienced traders

---

## 🎨 Dashboard Tips

### Visual Indicators

**Green Badge**: BUY signal
**Red Badge**: SELL signal
**Green Dot**: Broker connected
**Red Dot**: Broker disconnected
**Green Button**: Buy action
**Red Button**: Sell action

### Keyboard Shortcuts

- **F5**: Refresh page
- **Ctrl+R**: Reload signals
- **Esc**: Close modal (when open)

### Mobile Usage

- Dashboard is mobile-responsive
- Works on tablets and phones
- Touch-friendly buttons
- Swipe to scroll table

---

## ⚠️ Important Warnings

### Before Trading

1. ✅ **Test with Dry Run First**
   - Use dry run mode for 1-2 weeks
   - Understand the interface
   - Learn the workflow

2. ✅ **Start Small**
   - Begin with 1-2 orders
   - Use small position sizes
   - Gradually increase

3. ✅ **Monitor Actively**
   - Don't leave unattended
   - Check positions regularly
   - Have manual access ready

4. ✅ **Use Stop Losses**
   - Always enable bracket orders
   - Never trade without SL
   - Respect your stops

5. ✅ **Check Market Hours**
   - Trade only 9:15 AM - 3:30 PM IST
   - Avoid first 15 minutes
   - Square off intraday by 3:20 PM

### Common Mistakes to Avoid

❌ **Don't:**
- Trade without connecting broker first
- Disable dry run without testing
- Ignore confirmation dialogs
- Trade during market close
- Exceed your risk limits
- Chase losing trades
- Overtrade

✅ **Do:**
- Test thoroughly with dry run
- Read all confirmation messages
- Review trade details before executing
- Keep position sizes small initially
- Follow your trading plan
- Track all trades
- Learn from mistakes

---

## 🔧 Troubleshooting

### Issue: Can't Connect to Broker

**Solutions:**
1. Check credentials in .env file
2. Verify TOTP token is correct (secret key, not 6-digit code)
3. Ensure API key is active
4. Check internet connection
5. Try refreshing the page

### Issue: Trade Buttons Disabled

**Solutions:**
1. Connect to broker first
2. Check broker status (should be green)
3. Refresh the page
4. Re-authenticate if needed

### Issue: No Signals Showing

**Solutions:**
1. Check if server is running
2. Click "🔄 Refresh" button
3. Check market hours (9:15 AM - 3:30 PM IST)
4. Verify strategies are working
5. Check server logs

### Issue: Order Failed

**Solutions:**
1. Check available funds
2. Verify symbol is tradeable
3. Ensure market is open
4. Check order parameters
5. Review Angel Broking app

---

## 📊 Example Trading Session

### Scenario: Morning Trading (9:30 AM)

**Step 1: Setup (2 minutes)**
```
✅ Start server
✅ Open dashboard
✅ Connect to broker
✅ Status: Connected ✓
```

**Step 2: Review Signals (3 minutes)**
```
Total Signals: 18
Buy Count: 12
Sell Count: 6

Top 3:
- RELIANCE BUY (80)
- TCS BUY (78)
- INFY BUY (76)
```

**Step 3: Select Trade (1 minute)**
```
Signal: RELIANCE
Strategy: trend_breakout
Direction: BUY
Entry: ₹1,285.50
SL: ₹1,275.00
Target: ₹1,310.00
RR: 2.5x
Confidence: 80%
Qty: 100 shares
```

**Step 4: Execute (1 minute)**
```
✅ Click "📈 Buy"
✅ Product Type: INTRADAY
✅ Order Type: LIMIT
✅ Bracket Order: ON
✅ Dry Run: OFF (after testing)
✅ Confirm
✅ Order Placed!
```

**Step 5: Monitor**
```
- Check Angel Broking app
- Verify order status
- Monitor position
- Wait for target or SL
```

**Result:**
```
✅ Target hit at ₹1,310.00
✅ Profit: ₹2,450 (100 shares × ₹24.50)
✅ Trade successful!
```

---

## 📚 Additional Resources

### Documentation
- **Setup Guide**: `ANGEL_BROKING_SETUP.md`
- **Complete Integration**: `BROKER_INTEGRATION_GUIDE.md`
- **Strategy Details**: `STRATEGY_GUIDE.md`
- **Backtest Results**: `BACKTEST_RESULTS.md`

### API Endpoints
- Dashboard: http://127.0.0.1:8000/dashboard
- API Docs: http://127.0.0.1:8000/docs
- Signals: http://127.0.0.1:8000/signals

### Support
- Review documentation first
- Check troubleshooting section
- Test with dry run mode
- Start with small amounts

---

## ✅ Pre-Trading Checklist

Before your first live trade:

- [ ] Tested with dry run for 1+ week
- [ ] Understand all dashboard features
- [ ] Know how to connect broker
- [ ] Can execute test trades
- [ ] Understand product types
- [ ] Know how bracket orders work
- [ ] Have sufficient funds
- [ ] Set appropriate risk limits
- [ ] Know how to monitor positions
- [ ] Have Angel Broking app ready
- [ ] Understand market hours
- [ ] Read all warnings
- [ ] Ready to monitor actively

---

## 🎓 Learning Path

### Week 1: Familiarization
- Day 1-2: Explore dashboard interface
- Day 3-4: Practice connecting broker
- Day 5-7: Execute dry run trades

### Week 2-3: Dry Run Trading
- Daily: Execute 3-5 dry run trades
- Track "paper" results
- Learn the workflow
- Build confidence

### Week 4: Transition to Live
- Day 1-2: Execute 1 live trade (small size)
- Day 3-4: Execute 2 live trades
- Day 5-7: Execute 3-5 live trades

### Month 2+: Scale Up
- Increase position sizes gradually
- Add more strategies
- Optimize parameters
- Track performance

---

## 🏆 Success Tips

1. **Be Patient**: Don't rush into live trading
2. **Start Small**: Begin with minimum position sizes
3. **Stay Disciplined**: Follow your trading plan
4. **Keep Learning**: Review each trade
5. **Manage Risk**: Never risk more than 1-2% per trade
6. **Stay Calm**: Don't let emotions drive decisions
7. **Track Everything**: Maintain detailed trade journal
8. **Review Regularly**: Analyze weekly performance

---

**Remember: The dashboard makes trading easy, but you still need discipline, risk management, and patience to succeed!**

*Last Updated: February 20, 2026*  
*Version: 0.3.0*  
*NSE Trading Assistant - Interactive Dashboard*
