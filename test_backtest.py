#!/usr/bin/env python3
"""Quick backtest test"""
from app.services.backtester import Backtester

# Test on 5 symbols
symbols = ["RELIANCE", "TCS", "INFY", "HDFCBANK", "ICICIBANK"]

print("Running backtest on 5 symbols (60 days)...")
print("This may take 2-3 minutes...\n")

backtester = Backtester(capital=100000, risk_per_trade_pct=1.0, min_rr=1.5)
result = backtester.backtest_portfolio(symbols, days=60, interval="1d")
report = backtester.generate_report(result)

print("\n")
print(report)

# Save to file
with open("backtest_results.txt", "w") as f:
    f.write(report)
    f.write("\n\n")
    f.write("SAMPLE TRADES (First 20):\n")
    f.write("-" * 80 + "\n")
    for i, trade in enumerate(result.trades[:20], 1):
        f.write(f"{i}. {trade.symbol} | {trade.strategy} | Entry: ₹{trade.entry:.2f} | ")
        f.write(f"Exit: ₹{trade.exit_price:.2f} | P&L: ₹{trade.pnl:.2f} | {trade.status.upper()}\n")

print("\nResults saved to: backtest_results.txt")
