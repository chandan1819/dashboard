# Quick Reference Card - NSE Trading Assistant

## 🚀 Quick Start

### Start Server
```bash
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Stop Server
```bash
# Find process
ps aux | grep uvicorn
# Kill it
kill <PID>
```

---

## 📊 API Endpoints

### 1. Health Check
```bash
curl http://127.0.0.1:8000/health
```

### 2. Quick Signals (Default Settings)
```bash
curl http://127.0.0.1:8000/signals
```

### 3. Custom Scan
```bash
curl -X POST http://127.0.0.1:8000/scan \
  -H "Content-Type: application/json" \
  -d '{
    "capital": 500000,
    "risk_per_trade_pct": 1.0,
    "min_rr": 1.8,
    "top_n": 10
  }'
```

### 4. Live Dashboard
```
http://127.0.0.1:8000/dashboard
```

### 5. API Documentation
```
http://127.0.0.1:8000/docs
```

---

## ⚙️ Scan Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `capital` | float | 100000 | Total capital available |
| `risk_per_trade_pct` | float | 1.0 | Risk % per trade (1-2% recommended) |
| `min_rr` | float | 1.5 | Minimum risk-reward ratio |
| `top_n` | int | 10 | Number of top signals to return |
| `symbols` | list | All Nifty 50 | Custom symbol list |
| `data_mode` | string | "auto" | "auto", "live", or "mock" |
| `interval` | string | "5m" | "1m", "5m", "15m", "30m", "1h", "1d" |

---

## 📈 Strategies Overview

| Strategy | Confidence | RR Target | Best For |
|----------|-----------|-----------|----------|
| trend_breakout | 75-80% | 2.5x | Strong trends |
| momentum_surge | 72-78% | 2.5x | Accelerating moves |
| ema_crossover | 74-79% | 2.5x | Trend changes |
| pullback | 70-75% | 2.0x | Uptrend dips |
| support_bounce | 68-73% | 2.0x | Support levels |
| mean_reversion | 65-70% | 1.5x | Oversold conditions |

---

## 🎯 Signal Interpretation

### Signal Fields Explained:
- **symbol**: Stock ticker (e.g., RELIANCE)
- **strategy**: Which strategy generated it
- **direction**: BUY or SELL
- **entry**: Entry price
- **stop_loss**: Stop loss price (exit if hit)
- **target**: Target price (profit taking)
- **rr**: Risk-reward ratio (target/risk)
- **confidence**: Signal quality (0.65-0.80)
- **position_size**: Number of shares to buy
- **risk_amount**: Money at risk (capital × risk%)
- **note**: Strategy details + RSI value

### Example Signal:
```json
{
  "symbol": "ICICIBANK",
  "strategy": "trend_breakout",
  "direction": "BUY",
  "entry": 1424.9,
  "stop_loss": 1421.17,
  "target": 1434.22,
  "rr": 2.5,
  "confidence": 0.8,
  "position_size": 1340,
  "risk_amount": 5000.0,
  "note": "[live] Breakout above 20-high, RSI:63.3"
}
```

**How to Trade This:**
1. Buy 1340 shares of ICICIBANK at ₹1424.9
2. Set stop loss at ₹1421.17 (risk: ₹5000)
3. Set target at ₹1434.22 (potential profit: ₹12,500)
4. Risk-reward: 2.5:1 (risk ₹5k to make ₹12.5k)

---

## 🔍 RSI Interpretation

| RSI Range | Meaning | Action |
|-----------|---------|--------|
| 0-30 | Oversold | Consider buying (mean reversion) |
| 30-40 | Slightly oversold | Good for pullbacks |
| 40-60 | Neutral | Trend-following strategies |
| 60-70 | Slightly overbought | Good for breakouts |
| 70-80 | Overbought | Caution on new longs |
| 80-100 | Extremely overbought | Avoid buying |

---

## 💰 Position Sizing Formula

```
Risk Amount = Capital × (Risk % / 100)
Per Share Risk = Entry Price - Stop Loss
Position Size = Risk Amount / Per Share Risk
```

**Example:**
- Capital: ₹500,000
- Risk: 1%
- Entry: ₹1000
- Stop Loss: ₹990

```
Risk Amount = 500,000 × 0.01 = ₹5,000
Per Share Risk = 1000 - 990 = ₹10
Position Size = 5,000 / 10 = 500 shares
```

---

## 📋 All Nifty 50 Symbols

```
RELIANCE, TCS, HDFCBANK, INFY, ICICIBANK, HINDUNILVR, ITC, SBIN,
BHARTIARTL, BAJFINANCE, KOTAKBANK, LT, HCLTECH, AXISBANK, ASIANPAINT,
MARUTI, SUNPHARMA, TITAN, ULTRACEMCO, NESTLEIND, WIPRO, ADANIENT,
ONGC, NTPC, POWERGRID, TATAMOTORS, TATASTEEL, BAJAJFINSV, M&M, TECHM,
COALINDIA, HINDALCO, INDUSINDBK, JSWSTEEL, GRASIM, CIPLA, DRREDDY,
EICHERMOT, APOLLOHOSP, DIVISLAB, HEROMOTOCO, BRITANNIA, TATACONSUM,
BAJAJ-AUTO, ADANIPORTS, BPCL, SHRIRAMFIN, LTIM, SBILIFE, HDFCLIFE
```

---

## 🛠️ Troubleshooting

### No Signals Generated?
- Check if markets are open (for live data)
- Try `"data_mode": "mock"` for testing
- Lower `min_rr` to 1.2 or 1.5
- Check server logs: `cat server.log`

### Getting Mock Data Instead of Live?
- Markets might be closed
- Symbol might not exist on Yahoo Finance
- Use `"data_mode": "live"` to force live only
- Check symbol format: Should be "RELIANCE" not "RELIANCE.NS"

### Server Not Starting?
```bash
# Check if port 8000 is in use
lsof -i :8000
# Kill existing process
kill -9 <PID>
# Restart server
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Dependencies Issues?
```bash
source .venv/bin/activate
pip install -r requirements.txt --upgrade
```

---

## 📊 Sample Workflows

### Morning Routine (Market Open):
```bash
# 1. Start server
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &

# 2. Get signals
curl http://127.0.0.1:8000/signals | python3 -m json.tool > signals.json

# 3. Open dashboard
open http://127.0.0.1:8000/dashboard

# 4. Review top 10 signals
# 5. Paper trade or execute
```

### Intraday Scanning:
```bash
# 5-minute timeframe for day trading
curl -X POST http://127.0.0.1:8000/scan \
  -H "Content-Type: application/json" \
  -d '{
    "capital": 500000,
    "risk_per_trade_pct": 1.0,
    "min_rr": 2.0,
    "top_n": 5,
    "interval": "5m",
    "data_mode": "live"
  }'
```

### Swing Trading:
```bash
# 1-hour or daily timeframe
curl -X POST http://127.0.0.1:8000/scan \
  -H "Content-Type: application/json" \
  -d '{
    "capital": 1000000,
    "risk_per_trade_pct": 1.0,
    "min_rr": 2.5,
    "top_n": 10,
    "interval": "1h",
    "data_mode": "live"
  }'
```

### Specific Stocks Only:
```bash
curl -X POST http://127.0.0.1:8000/scan \
  -H "Content-Type: application/json" \
  -d '{
    "symbols": ["RELIANCE", "TCS", "INFY", "HDFCBANK"],
    "capital": 500000,
    "risk_per_trade_pct": 1.0,
    "min_rr": 1.8
  }'
```

---

## 📝 Trade Journal Template

Track your trades in a spreadsheet:

| Date | Symbol | Strategy | Entry | SL | Target | RR | Qty | Risk | Result | P/L | Notes |
|------|--------|----------|-------|----|----|----|----|------|--------|-----|-------|
| 2024-02-20 | ICICIBANK | trend_breakout | 1424.9 | 1421.17 | 1434.22 | 2.5 | 1340 | 5000 | Win | +12500 | RSI 63.3 |

---

## 🎓 Learning Resources

### Technical Analysis:
- RSI: Relative Strength Index (momentum oscillator)
- EMA: Exponential Moving Average (trend indicator)
- ATR: Average True Range (volatility measure)
- Support/Resistance: Price levels where buying/selling pressure exists

### Risk Management:
- Never risk more than 1-2% per trade
- Use stop losses always
- Position size based on stop distance
- Diversify across multiple signals

### Strategy Testing:
- Paper trade for 2-4 weeks minimum
- Track win rate, average RR, expectancy
- Adjust based on results
- Focus on process, not individual trades

---

## 🔗 Useful Links

- **Swagger API Docs**: http://127.0.0.1:8000/docs
- **ReDoc API Docs**: http://127.0.0.1:8000/redoc
- **Live Dashboard**: http://127.0.0.1:8000/dashboard
- **Health Check**: http://127.0.0.1:8000/health

---

## 💡 Pro Tips

1. **Best Times to Scan**: 
   - 9:30-10:00 AM (market open)
   - 2:00-3:00 PM (afternoon session)
   - 3:15-3:30 PM (closing moves)

2. **Signal Selection**:
   - Focus on confidence > 0.75
   - Prefer RR > 2.0
   - Check RSI is in optimal range
   - Verify trend alignment

3. **Risk Management**:
   - Start with 0.5% risk per trade
   - Increase to 1% after consistent results
   - Never exceed 2% per trade
   - Max 5-10 positions at once

4. **Performance Tracking**:
   - Track every trade (wins and losses)
   - Calculate weekly/monthly stats
   - Identify best strategies for you
   - Adjust based on data, not emotions

---

**Remember**: Consistency beats perfection. Follow your system, manage risk, and let probability work in your favor over time.
