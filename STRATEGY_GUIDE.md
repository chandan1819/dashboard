# Trading Strategy Guide - Improved Signals

## Overview
This system now includes 6 enhanced strategies designed for better profitability on Nifty 50 stocks.

## Strategies Implemented

### 1. Trend Breakout (Confidence: 75-80%)
**Logic:**
- Identifies when price breaks above 20-period high
- Uses RSI to avoid overbought entries (RSI < 75)
- Dynamic stop loss using ATR (Average True Range)
- Target: 2.5x risk-reward ratio

**Entry Conditions:**
- Price > 20-period high
- RSI between 60-75 (sweet spot: 60-70)
- Not in extreme overbought territory

**Profitability Factors:**
- Catches strong momentum moves
- ATR-based stops adapt to volatility
- Higher confidence when RSI is in optimal range

---

### 2. Momentum Surge (Confidence: 72-78%)
**Logic:**
- Detects strong upward momentum using SMA5 vs SMA10
- Confirms with RSI momentum (55-75 range)
- Enters during acceleration phase

**Entry Conditions:**
- SMA5 > SMA10 by at least 1.5%
- RSI between 55-75
- Strong momentum but not overextended

**Profitability Factors:**
- Rides strong trends early
- Avoids late entries (RSI filter)
- 2.5x RR target captures momentum

---

### 3. EMA Crossover (Confidence: 74-79%)
**Logic:**
- Classic crossover: EMA9 crosses above EMA21
- RSI confirmation prevents false signals
- Catches trend changes early

**Entry Conditions:**
- EMA9 crosses above EMA21
- RSI between 45-70
- Fresh crossover signal

**Profitability Factors:**
- Proven technical pattern
- Early trend detection
- High confidence in optimal RSI range

---

### 4. Pullback Strategy (Confidence: 70-75%)
**Logic:**
- Buys dips in established uptrends
- Uses EMA20 > EMA50 for trend confirmation
- Enters when price pulls back to EMA20

**Entry Conditions:**
- EMA20 > EMA50 (uptrend)
- Price near EMA20 (±1.5%)
- RSI between 35-60 (not overbought)

**Profitability Factors:**
- Lower risk entries in uptrends
- Better entry prices than chasing
- Trend continuation probability high

---

### 5. Support Bounce (Confidence: 68-73%)
**Logic:**
- Identifies support levels (20-period low)
- Enters on bounce confirmation
- Targets resistance or 2x risk

**Entry Conditions:**
- Price near 20-period support
- Recent bounce confirmed
- RSI between 30-55 (oversold recovery)

**Profitability Factors:**
- Defined risk at support level
- Good risk-reward at support
- Mean reversion tendency

---

### 6. Mean Reversion (Confidence: 65-70%)
**Logic:**
- Buys oversold conditions
- Price stretched below 20-period SMA
- RSI confirms oversold state

**Entry Conditions:**
- Price > 2.5% below SMA20
- RSI < 35 (oversold)
- Minimum 1.5x RR to mean

**Profitability Factors:**
- Statistical edge in mean reversion
- Clear target (return to mean)
- Higher confidence when extremely oversold

---

## Key Improvements Over Original

### 1. Technical Indicators Added
- **RSI (Relative Strength Index)**: Prevents overbought/oversold entries
- **EMA (Exponential Moving Average)**: Better trend detection than SMA
- **ATR (Average True Range)**: Dynamic stops based on volatility
- **Volume**: Ready for volume confirmation (when live data available)

### 2. Better Entry Logic
- Multiple confirmation filters reduce false signals
- RSI ranges optimized for each strategy type
- Dynamic stops adapt to market volatility

### 3. Improved Risk Management
- ATR-based stops instead of fixed lookback
- Better risk-reward ratios (2.0x to 2.5x)
- Confidence scores reflect signal quality

### 4. More Strategies
- 6 strategies vs 3 original
- Different market conditions covered
- Diversified signal generation

### 5. All Nifty 50 Symbols
- Complete 50 stock coverage
- More opportunities per scan
- Better diversification

---

## Usage Tips

### For Best Results:
1. **Use live data mode** when markets are open for real-time signals
2. **Set minimum RR to 1.8+** to ensure profitable trades
3. **Focus on high confidence signals** (>0.70) for better win rate
4. **Diversify across strategies** - don't rely on just one
5. **Monitor multiple timeframes** - try 5m, 15m, 1h intervals

### Risk Management:
- Default 1% risk per trade is conservative and recommended
- Increase capital allocation for higher confidence signals
- Never risk more than 2% on a single trade
- Use the position sizing provided by the system

### Backtesting Recommendations:
- Test each strategy individually first
- Track win rate, average RR, and expectancy
- Adjust confidence thresholds based on results
- Consider market conditions (trending vs ranging)

---

## API Usage Examples

### Scan all Nifty 50 with improved strategies:
```bash
curl -X POST http://127.0.0.1:8000/scan \
  -H "Content-Type: application/json" \
  -d '{
    "capital": 500000,
    "risk_per_trade_pct": 1.0,
    "min_rr": 1.8,
    "top_n": 10,
    "data_mode": "auto",
    "interval": "15m"
  }'
```

### Get quick signals:
```bash
curl http://127.0.0.1:8000/signals
```

### View live dashboard:
Open browser: `http://127.0.0.1:8000/dashboard`

---

## Performance Expectations

### Win Rate Targets:
- Trend Breakout: 55-65%
- Momentum Surge: 50-60%
- EMA Crossover: 55-65%
- Pullback: 60-70%
- Support Bounce: 55-65%
- Mean Reversion: 50-60%

### Overall System:
- Expected win rate: 55-65% (with proper execution)
- Average RR: 2.0-2.5x
- Expectancy: Positive with disciplined risk management

**Note:** These are theoretical targets. Always backtest with historical data and paper trade before live trading.

---

## Next Steps for Further Improvement

1. **Add Volume Confirmation**: Filter signals with above-average volume
2. **Multi-Timeframe Analysis**: Confirm signals across timeframes
3. **Sector Rotation**: Weight signals by sector strength
4. **Machine Learning**: Train models on historical win/loss patterns
5. **Backtesting Engine**: Automated strategy performance testing
6. **Real-time Alerts**: Webhook/email notifications for high-confidence signals
7. **Options Strategies**: Add options-based strategies for Nifty 50

---

## Disclaimer

This is a paper trading system for educational purposes. Past performance does not guarantee future results. Always:
- Paper trade first
- Use proper risk management
- Never risk money you can't afford to lose
- Consult with a financial advisor before live trading
