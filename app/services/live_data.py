from __future__ import annotations

from typing import Dict, List, Optional

import yfinance as yf


def _period_for_interval(interval: str) -> str:
    if interval in {"1m", "2m", "5m", "15m", "30m", "60m", "90m"}:
        return "30d"
    if interval in {"1h"}:
        return "60d"
    return "1y"


def fetch_live_ohlc(symbol: str, candles: int = 120, interval: str = "5m") -> Optional[List[Dict[str, float]]]:
    """Fetch NSE OHLC using Yahoo Finance ticker mapping SYMBOL.NS."""
    ticker = f"{symbol}.NS"
    period = _period_for_interval(interval)

    try:
        df = yf.download(ticker, period=period, interval=interval, progress=False, auto_adjust=False)
    except Exception:
        return None

    if df is None or df.empty:
        return None

    df = df.tail(candles)
    rows: List[Dict[str, float]] = []
    for _, r in df.iterrows():
        try:
            o = float(r["Open"])
            h = float(r["High"])
            l = float(r["Low"])
            c = float(r["Close"])
        except Exception:
            continue
        rows.append({"open": round(o, 2), "high": round(h, 2), "low": round(l, 2), "close": round(c, 2)})

    return rows if rows else None
