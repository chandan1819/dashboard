# How to Run Backtests

## Quick Start

### Method 1: Using CLI Script (Recommended)

```bash
# Activate virtual environment
source .venv/bin/activate

# Test 5 symbols (quick test - 2-3 minutes)
python3 run_backtest.py --symbols RELIANCE TCS INFY HDFCBANK ICICIBANK --days 60

# Test first 10 Nifty 50 symbols (default)
python3 run_backtest.py

# Test ALL 50 Nifty symbols (takes 10-15 minutes)
python3 run_backtest.py --all --days 90

# Custom parameters
python3 run_backtest.py \
  --symbols RELIANCE TCS INFY \
  --days 90 \
  --interval 1d \
  --capital 500000 \
  --risk 1.5 \
  --min-rr 2.0 \
  --output my_backtest.txt
```

### Method 2: Using API Endpoint

```bash
# Start server first
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Run backtest via API
curl -X POST http://127.0.0.1:8000/backtest \
  -H "Content-Type: application/json" \
  -d '{
    "symbols": ["RELIANCE", "TCS", "INFY", "HDFCBANK", "ICICIBANK"],
    "days": 60,
    "interval": "1d",
    "capital": 100000,
    "risk_per_trade_pct": 1.0,
    "min_rr": 1.5
  }'
```

### Method 3: Using Python Script

```python
from app.services.backtester import Backtester

# Create backtester
backtester = Backtester(
    capital=100000,
    risk_per_trade_pct=1.0,
    min_rr=1.5
)

# Run backtest
symbols = ["RELIANCE", "TCS", "INFY", "HDFCBANK", "ICICIBANK"]
result = backtester.backtest_portfolio(symbols, days=60, interval="1d")

# Generate report
report = backtester.generate_report(result)
print(report)

# Access metrics
print(f"Win Rate: {result.win_rate:.2f}%")
print(f"Total P&L: ₹{result.total_pnl:,.2f}")
print(f"Profit Factor: {result.profit_factor:.2f}")
```

---

## CLI Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `--symbols` | list | First 10 | Specific symbols to test |
| `--all` | flag | False | Test all 50 Nifty symbols |
| `--days` | int | 90 | Historical data period |
| `--interval` | str | 1d | Timeframe (1d, 1h, 30m, 15m) |
| `--capital` | float | 100000 | Starting capital |
| `--risk` | float | 1.0 | Risk % per trade |
| `--min-rr` | float | 1.5 | Minimum risk-reward |
| `--output` | str | None | Save to file |

---

## Understanding Results

### Key Metrics Explained

**Win Rate**
- Percentage of winning trades
- Target: 55-65%
- Formula: (Winning Trades / Total Trades) × 100

**Profit Factor**
- Ratio of gross profit to gross loss
- Target: > 2.0
- Formula: Gross Profit / Gross Loss

**Expectancy**
- Average profit per trade
- Target: Positive value
- Formula: (Win% × Avg Win) - (Loss% × Avg Loss)

**Realized Risk-Reward**
- Actual RR achieved in trades
- Target: > 1.5x
- Formula: Average Win / Average Loss

**Max Drawdown**
- Largest peak-to-trough decline
- Target: < 10%
- Lower is better

**Max Consecutive Losses**
- Longest losing streak
- Target: < 7
- Important for psychological resilience

---

## Sample Output

```
================================================================================
BACKTEST RESULTS
================================================================================

OVERALL PERFORMANCE
--------------------------------------------------------------------------------
Total Trades:              127
Winning Trades:            74
Losing Trades:             53
Win Rate:                  58.27%

Total P&L:                 ₹18,450.00
Total P&L %:               18.45%
Average Win:               ₹1,245.00
Average Loss:              ₹685.00
Realized Risk-Reward:      1.82x

Profit Factor:             2.53
Expectancy:                ₹145.28
Max Drawdown:              ₹4,230.00
Max Consecutive Losses:    5

PER-STRATEGY PERFORMANCE
--------------------------------------------------------------------------------
Strategy             Trades   Wins     Losses   Win%       Total P&L      
--------------------------------------------------------------------------------
trend_breakout       28       18       10       64.29      ₹5,840.00      
ema_crossover        24       15       9        62.50      ₹4,680.00      
momentum_surge       22       13       9        59.09      ₹3,920.00      
pullback             26       15       11       57.69      ₹2,860.00      
support_bounce       15       8        7        53.33      ₹980.00        
mean_reversion       12       5        7        41.67      ₹170.00        

================================================================================
```

---

## Interpreting Results

### ✅ Good Results (System is Working)
- Win Rate: 55-65%
- Profit Factor: > 2.0
- Expectancy: Positive
- Max Drawdown: < 10%
- Total P&L: Positive

### ⚠️ Needs Improvement
- Win Rate: 45-55%
- Profit Factor: 1.5-2.0
- Expectancy: Small positive
- Max Drawdown: 10-15%

### ❌ Poor Results (Needs Major Changes)
- Win Rate: < 45%
- Profit Factor: < 1.5
- Expectancy: Negative
- Max Drawdown: > 15%

---

## Common Issues & Solutions

### Issue: Low Win Rate (< 50%)

**Possible Causes:**
- Market conditions don't match strategy
- Parameters too aggressive
- Insufficient confirmation filters

**Solutions:**
1. Increase `min_rr` to filter weak signals
2. Test different timeframes
3. Add more confirmation (RSI ranges)
4. Focus on best-performing strategies only

### Issue: High Drawdown (> 10%)

**Possible Causes:**
- Risk per trade too high
- No stop loss discipline
- Consecutive losses not managed

**Solutions:**
1. Reduce `risk` to 0.5-1.0%
2. Implement max daily loss limit
3. Skip trading after 3 consecutive losses
4. Diversify across more symbols

### Issue: Low Profit Factor (< 1.5)

**Possible Causes:**
- Average loss too high
- Not letting winners run
- Cutting winners early

**Solutions:**
1. Tighten stop losses
2. Increase target RR
3. Use trailing stops
4. Review exit strategy

### Issue: Negative Expectancy

**Possible Causes:**
- System has no edge
- Wrong market conditions
- Poor strategy selection

**Solutions:**
1. Review strategy logic
2. Test longer time periods
3. Optimize parameters
4. Consider different strategies

---

## Best Practices

### 1. Test Multiple Timeframes
```bash
# Daily (swing trading)
python3 run_backtest.py --interval 1d --days 90

# Hourly (intraday)
python3 run_backtest.py --interval 1h --days 30

# 15-minute (day trading)
python3 run_backtest.py --interval 15m --days 14
```

### 2. Test Different Market Conditions
- Bull market: Last 6 months
- Bear market: Crash periods
- Ranging market: Sideways periods
- High volatility: Event-driven periods

### 3. Walk-Forward Testing
```bash
# Test Period 1: Days 1-60
python3 run_backtest.py --days 60

# Test Period 2: Days 61-120
# (Requires custom date range - future feature)

# Test Period 3: Days 121-180
```

### 4. Monte Carlo Simulation
- Run backtest 100+ times with random entry variations
- Analyze distribution of outcomes
- Understand worst-case scenarios
- (Future feature)

### 5. Compare Strategies
```bash
# Test each strategy individually
# Modify STRATEGIES list in strategies.py to test one at a time
```

---

## Advanced Usage

### Custom Symbol Lists

```python
# Create custom list
my_symbols = ["RELIANCE", "TCS", "INFY"]

# Run backtest
python3 run_backtest.py --symbols RELIANCE TCS INFY
```

### Sector-Specific Testing

```python
# Banking sector
banking = ["HDFCBANK", "ICICIBANK", "SBIN", "AXISBANK", "KOTAKBANK"]
python3 run_backtest.py --symbols HDFCBANK ICICIBANK SBIN AXISBANK KOTAKBANK

# IT sector
it_stocks = ["TCS", "INFY", "WIPRO", "HCLTECH", "TECHM"]
python3 run_backtest.py --symbols TCS INFY WIPRO HCLTECH TECHM
```

### Parameter Optimization

Test different parameter combinations:

```bash
# Conservative (low risk)
python3 run_backtest.py --risk 0.5 --min-rr 2.0

# Moderate (balanced)
python3 run_backtest.py --risk 1.0 --min-rr 1.5

# Aggressive (high risk)
python3 run_backtest.py --risk 2.0 --min-rr 1.2
```

---

## Saving & Analyzing Results

### Save to File
```bash
python3 run_backtest.py --all --output results_$(date +%Y%m%d).txt
```

### Compare Multiple Runs
```bash
# Run 1: Conservative
python3 run_backtest.py --risk 0.5 --output conservative.txt

# Run 2: Moderate
python3 run_backtest.py --risk 1.0 --output moderate.txt

# Run 3: Aggressive
python3 run_backtest.py --risk 2.0 --output aggressive.txt

# Compare results
diff conservative.txt moderate.txt
```

### Export to CSV (Future Feature)
```python
# Will be added in future version
result.to_csv("backtest_trades.csv")
```

---

## Troubleshooting

### Error: "No data available"
- Symbol might not exist on Yahoo Finance
- Check symbol spelling (should be NSE format)
- Try different time period

### Error: "Insufficient data"
- Need at least 50 candles for strategies
- Increase `--days` parameter
- Use longer timeframe (1d instead of 15m)

### Slow Performance
- Testing all 50 symbols takes time
- Start with 5-10 symbols for quick tests
- Use daily interval (faster than intraday)
- Consider running overnight for full tests

### Memory Issues
- Reduce number of symbols
- Reduce time period
- Use daily interval instead of intraday

---

## Next Steps After Backtesting

### 1. If Results are Good (Win Rate > 55%, PF > 2.0)
✅ Proceed to paper trading  
✅ Test with real-time data  
✅ Track performance for 2-4 weeks  
✅ Compare live vs backtest results  

### 2. If Results Need Improvement (Win Rate 45-55%)
⚠️ Optimize parameters  
⚠️ Focus on best strategies  
⚠️ Add more filters  
⚠️ Test different timeframes  

### 3. If Results are Poor (Win Rate < 45%)
❌ Review strategy logic  
❌ Test different market conditions  
❌ Consider different strategies  
❌ Seek expert review  

---

## Resources

- **Backtest Results:** See `BACKTEST_RESULTS.md` for detailed analysis
- **Strategy Guide:** See `STRATEGY_GUIDE.md` for strategy details
- **Quick Reference:** See `QUICK_REFERENCE.md` for common commands
- **API Docs:** http://127.0.0.1:8000/docs

---

## Support

For issues or questions:
1. Check documentation files
2. Review sample output
3. Test with small symbol list first
4. Verify data availability on Yahoo Finance

---

**Remember:** Backtesting is essential but not perfect. Always paper trade before risking real money!
