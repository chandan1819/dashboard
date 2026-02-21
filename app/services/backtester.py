"""
Backtesting engine for strategy validation
"""
from __future__ import annotations

from typing import List, Dict, Optional
from datetime import datetime, timedelta
import yfinance as yf

from app.core.schemas import Signal
from app.services.strategies import STRATEGIES
from app.core.risk_manager import RiskManager


class Trade:
    def __init__(self, signal: Signal, entry_date: str):
        self.symbol = signal.symbol
        self.strategy = signal.strategy
        self.direction = signal.direction
        self.entry = signal.entry
        self.stop_loss = signal.stop_loss
        self.target = signal.target
        self.rr = signal.rr
        self.confidence = signal.confidence
        self.position_size = signal.position_size
        self.entry_date = entry_date
        self.exit_date: Optional[str] = None
        self.exit_price: Optional[float] = None
        self.exit_reason: Optional[str] = None
        self.pnl: float = 0.0
        self.pnl_pct: float = 0.0
        self.status: str = "open"  # open, win, loss


class BacktestResult:
    def __init__(self):
        self.trades: List[Trade] = []
        self.total_trades = 0
        self.winning_trades = 0
        self.losing_trades = 0
        self.win_rate = 0.0
        self.total_pnl = 0.0
        self.total_pnl_pct = 0.0
        self.avg_win = 0.0
        self.avg_loss = 0.0
        self.avg_rr_realized = 0.0
        self.profit_factor = 0.0
        self.expectancy = 0.0
        self.max_drawdown = 0.0
        self.max_consecutive_losses = 0
        self.strategy_performance: Dict[str, Dict] = {}
        
    def calculate_metrics(self):
        """Calculate all performance metrics"""
        if not self.trades:
            return
        
        self.total_trades = len(self.trades)
        wins = [t for t in self.trades if t.status == "win"]
        losses = [t for t in self.trades if t.status == "loss"]
        
        self.winning_trades = len(wins)
        self.losing_trades = len(losses)
        self.win_rate = (self.winning_trades / self.total_trades * 100) if self.total_trades > 0 else 0
        
        # PnL calculations
        self.total_pnl = sum(t.pnl for t in self.trades)
        self.total_pnl_pct = sum(t.pnl_pct for t in self.trades)
        
        # Average win/loss
        if wins:
            self.avg_win = sum(t.pnl for t in wins) / len(wins)
        if losses:
            self.avg_loss = abs(sum(t.pnl for t in losses) / len(losses))
        
        # Realized RR
        if losses and self.avg_loss > 0:
            self.avg_rr_realized = self.avg_win / self.avg_loss if wins else 0
        
        # Profit factor
        gross_profit = sum(t.pnl for t in wins) if wins else 0
        gross_loss = abs(sum(t.pnl for t in losses)) if losses else 0
        self.profit_factor = (gross_profit / gross_loss) if gross_loss > 0 else 0
        
        # Expectancy
        win_prob = self.win_rate / 100
        loss_prob = 1 - win_prob
        self.expectancy = (win_prob * self.avg_win) - (loss_prob * self.avg_loss)
        
        # Max drawdown
        cumulative = 0
        peak = 0
        max_dd = 0
        for trade in self.trades:
            cumulative += trade.pnl
            if cumulative > peak:
                peak = cumulative
            drawdown = peak - cumulative
            if drawdown > max_dd:
                max_dd = drawdown
        self.max_drawdown = max_dd
        
        # Max consecutive losses
        current_streak = 0
        max_streak = 0
        for trade in self.trades:
            if trade.status == "loss":
                current_streak += 1
                max_streak = max(max_streak, current_streak)
            else:
                current_streak = 0
        self.max_consecutive_losses = max_streak
        
        # Per-strategy performance
        strategies = set(t.strategy for t in self.trades)
        for strategy in strategies:
            strat_trades = [t for t in self.trades if t.strategy == strategy]
            strat_wins = [t for t in strat_trades if t.status == "win"]
            strat_losses = [t for t in strat_trades if t.status == "loss"]
            
            self.strategy_performance[strategy] = {
                "total": len(strat_trades),
                "wins": len(strat_wins),
                "losses": len(strat_losses),
                "win_rate": (len(strat_wins) / len(strat_trades) * 100) if strat_trades else 0,
                "total_pnl": sum(t.pnl for t in strat_trades),
                "avg_win": sum(t.pnl for t in strat_wins) / len(strat_wins) if strat_wins else 0,
                "avg_loss": abs(sum(t.pnl for t in strat_losses) / len(strat_losses)) if strat_losses else 0,
            }


class Backtester:
    def __init__(self, capital: float = 100000, risk_per_trade_pct: float = 1.0, min_rr: float = 1.5):
        self.capital = capital
        self.risk_per_trade_pct = risk_per_trade_pct
        self.min_rr = min_rr
        
    def fetch_historical_data(self, symbol: str, days: int = 90, interval: str = "1d") -> Optional[List[Dict]]:
        """Fetch historical OHLC data"""
        ticker = f"{symbol}.NS"
        try:
            df = yf.download(ticker, period=f"{days}d", interval=interval, progress=False, auto_adjust=False)
            if df is None or df.empty:
                return None
            
            rows = []
            for idx, r in df.iterrows():
                try:
                    rows.append({
                        "date": idx.strftime("%Y-%m-%d"),
                        "open": float(r["Open"]),
                        "high": float(r["High"]),
                        "low": float(r["Low"]),
                        "close": float(r["Close"]),
                        "volume": int(r["Volume"]) if "Volume" in r else 0,
                    })
                except Exception:
                    continue
            return rows if rows else None
        except Exception:
            return None
    
    def simulate_trade(self, signal: Signal, future_data: List[Dict]) -> Trade:
        """Simulate a trade with future price data"""
        trade = Trade(signal, future_data[0]["date"])
        
        # Simulate holding the trade for up to 10 days or until target/SL hit
        for i, candle in enumerate(future_data[:10]):
            # Check stop loss hit
            if signal.direction == "BUY":
                if candle["low"] <= signal.stop_loss:
                    trade.exit_price = signal.stop_loss
                    trade.exit_date = candle["date"]
                    trade.exit_reason = "stop_loss"
                    trade.status = "loss"
                    trade.pnl = (trade.exit_price - signal.entry) * signal.position_size
                    trade.pnl_pct = ((trade.exit_price - signal.entry) / signal.entry) * 100
                    break
                
                # Check target hit
                if candle["high"] >= signal.target:
                    trade.exit_price = signal.target
                    trade.exit_date = candle["date"]
                    trade.exit_reason = "target"
                    trade.status = "win"
                    trade.pnl = (trade.exit_price - signal.entry) * signal.position_size
                    trade.pnl_pct = ((trade.exit_price - signal.entry) / signal.entry) * 100
                    break
        
        # If still open after 10 days, close at market
        if trade.status == "open" and future_data:
            last_candle = future_data[min(9, len(future_data)-1)]
            trade.exit_price = last_candle["close"]
            trade.exit_date = last_candle["date"]
            trade.exit_reason = "time_exit"
            trade.pnl = (trade.exit_price - signal.entry) * signal.position_size
            trade.pnl_pct = ((trade.exit_price - signal.entry) / signal.entry) * 100
            trade.status = "win" if trade.pnl > 0 else "loss"
        
        return trade
    
    def backtest_symbol(self, symbol: str, days: int = 90, interval: str = "1d") -> List[Trade]:
        """Backtest all strategies on a single symbol"""
        trades = []
        
        # Fetch historical data
        historical_data = self.fetch_historical_data(symbol, days, interval)
        if not historical_data or len(historical_data) < 60:
            return trades
        
        # Walk forward through history
        lookback = 50  # Need 50 candles for strategies
        for i in range(lookback, len(historical_data) - 10):
            # Get candles for signal generation
            candles = [
                {
                    "open": h["open"],
                    "high": h["high"],
                    "low": h["low"],
                    "close": h["close"],
                    "volume": h.get("volume", 0),
                }
                for h in historical_data[i-lookback:i]
            ]
            
            # Generate signals
            for strategy in STRATEGIES:
                raw_signal = strategy(symbol, candles)
                if not raw_signal:
                    continue
                
                # Apply risk management
                signal = RiskManager.apply(
                    signal=raw_signal,
                    capital=self.capital,
                    risk_per_trade_pct=self.risk_per_trade_pct,
                    min_rr=self.min_rr,
                )
                
                if not signal:
                    continue
                
                # Simulate trade with future data
                future_data = historical_data[i:i+10]
                trade = self.simulate_trade(signal, future_data)
                trades.append(trade)
        
        return trades
    
    def backtest_portfolio(self, symbols: List[str], days: int = 90, interval: str = "1d") -> BacktestResult:
        """Backtest all strategies on multiple symbols"""
        result = BacktestResult()
        
        print(f"Backtesting {len(symbols)} symbols over {days} days...")
        
        for i, symbol in enumerate(symbols):
            print(f"  [{i+1}/{len(symbols)}] Testing {symbol}...", end=" ")
            trades = self.backtest_symbol(symbol, days, interval)
            result.trades.extend(trades)
            print(f"{len(trades)} trades")
        
        result.calculate_metrics()
        return result
    
    def generate_report(self, result: BacktestResult) -> str:
        """Generate a formatted backtest report"""
        report = []
        report.append("=" * 80)
        report.append("BACKTEST RESULTS")
        report.append("=" * 80)
        report.append("")
        
        # Overall metrics
        report.append("OVERALL PERFORMANCE")
        report.append("-" * 80)
        report.append(f"Total Trades:              {result.total_trades}")
        report.append(f"Winning Trades:            {result.winning_trades}")
        report.append(f"Losing Trades:             {result.losing_trades}")
        report.append(f"Win Rate:                  {result.win_rate:.2f}%")
        report.append("")
        report.append(f"Total P&L:                 ₹{result.total_pnl:,.2f}")
        report.append(f"Total P&L %:               {result.total_pnl_pct:.2f}%")
        report.append(f"Average Win:               ₹{result.avg_win:,.2f}")
        report.append(f"Average Loss:              ₹{result.avg_loss:,.2f}")
        report.append(f"Realized Risk-Reward:      {result.avg_rr_realized:.2f}x")
        report.append("")
        report.append(f"Profit Factor:             {result.profit_factor:.2f}")
        report.append(f"Expectancy:                ₹{result.expectancy:,.2f}")
        report.append(f"Max Drawdown:              ₹{result.max_drawdown:,.2f}")
        report.append(f"Max Consecutive Losses:    {result.max_consecutive_losses}")
        report.append("")
        
        # Per-strategy performance
        report.append("PER-STRATEGY PERFORMANCE")
        report.append("-" * 80)
        report.append(f"{'Strategy':<20} {'Trades':<8} {'Wins':<8} {'Losses':<8} {'Win%':<10} {'Total P&L':<15}")
        report.append("-" * 80)
        
        for strategy, perf in sorted(result.strategy_performance.items(), key=lambda x: x[1]["total_pnl"], reverse=True):
            report.append(
                f"{strategy:<20} {perf['total']:<8} {perf['wins']:<8} {perf['losses']:<8} "
                f"{perf['win_rate']:<10.2f} ₹{perf['total_pnl']:<15,.2f}"
            )
        
        report.append("")
        report.append("=" * 80)
        
        return "\n".join(report)
