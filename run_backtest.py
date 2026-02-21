#!/usr/bin/env python3
"""
CLI script to run backtests on NSE Trading Assistant strategies
"""
import argparse
import sys
from app.services.backtester import Backtester
from app.data.symbols import DEFAULT_NSE_SYMBOLS


def main():
    parser = argparse.ArgumentParser(description="Backtest NSE Trading Strategies")
    parser.add_argument(
        "--symbols",
        nargs="+",
        default=None,
        help="List of symbols to backtest (default: first 10 Nifty 50)",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Backtest all 50 Nifty symbols (takes longer)",
    )
    parser.add_argument(
        "--days",
        type=int,
        default=90,
        help="Number of days of historical data (default: 90)",
    )
    parser.add_argument(
        "--interval",
        type=str,
        default="1d",
        choices=["1d", "1h", "30m", "15m"],
        help="Timeframe interval (default: 1d)",
    )
    parser.add_argument(
        "--capital",
        type=float,
        default=100000,
        help="Starting capital (default: 100000)",
    )
    parser.add_argument(
        "--risk",
        type=float,
        default=1.0,
        help="Risk per trade percentage (default: 1.0)",
    )
    parser.add_argument(
        "--min-rr",
        type=float,
        default=1.5,
        help="Minimum risk-reward ratio (default: 1.5)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Output file for results (default: print to console)",
    )
    
    args = parser.parse_args()
    
    # Determine symbols to test
    if args.all:
        symbols = DEFAULT_NSE_SYMBOLS
        print(f"Backtesting ALL {len(symbols)} Nifty 50 symbols...")
    elif args.symbols:
        symbols = args.symbols
        print(f"Backtesting {len(symbols)} custom symbols...")
    else:
        symbols = DEFAULT_NSE_SYMBOLS[:10]
        print(f"Backtesting first 10 Nifty 50 symbols (use --all for all 50)...")
    
    print(f"Parameters: {args.days} days, {args.interval} interval, ₹{args.capital:,.0f} capital, {args.risk}% risk")
    print("-" * 80)
    print()
    
    # Run backtest
    backtester = Backtester(
        capital=args.capital,
        risk_per_trade_pct=args.risk,
        min_rr=args.min_rr,
    )
    
    result = backtester.backtest_portfolio(symbols, args.days, args.interval)
    report = backtester.generate_report(result)
    
    # Output results
    if args.output:
        with open(args.output, "w") as f:
            f.write(report)
        print(f"\nResults saved to: {args.output}")
    else:
        print("\n")
        print(report)
    
    # Print summary
    print("\n")
    print("QUICK SUMMARY")
    print("-" * 80)
    print(f"Win Rate:        {result.win_rate:.2f}%")
    print(f"Total P&L:       ₹{result.total_pnl:,.2f}")
    print(f"Profit Factor:   {result.profit_factor:.2f}")
    print(f"Expectancy:      ₹{result.expectancy:,.2f}")
    print(f"Realized RR:     {result.avg_rr_realized:.2f}x")
    print()
    
    # Exit code based on profitability
    if result.total_pnl > 0 and result.win_rate >= 50:
        print("✅ Backtest PASSED - Profitable system!")
        return 0
    else:
        print("⚠️  Backtest needs improvement - Consider adjusting parameters")
        return 1


if __name__ == "__main__":
    sys.exit(main())
