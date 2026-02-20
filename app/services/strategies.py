from __future__ import annotations

from typing import Callable, List, Optional

from app.core.schemas import Signal


def _base_signal(symbol: str, strategy: str, direction: str, entry: float, stop_loss: float, target: float, confidence: float, note: str) -> Signal:
    return Signal(
        symbol=symbol,
        strategy=strategy,
        direction=direction,
        entry=round(entry, 2),
        stop_loss=round(stop_loss, 2),
        target=round(target, 2),
        rr=0.0,
        confidence=round(confidence, 2),
        position_size=0,
        risk_amount=0.0,
        note=note,
    )


def trend_breakout(symbol: str, candles: List[dict]) -> Optional[Signal]:
    closes = [c["close"] for c in candles]
    highs = [c["high"] for c in candles]
    last_close = closes[-1]
    prev_20_high = max(highs[-21:-1])

    if last_close > prev_20_high * 0.995:
        entry = last_close
        stop_loss = min(c["low"] for c in candles[-5:])
        target = entry + 2 * (entry - stop_loss)
        return _base_signal(symbol, "trend_breakout", "BUY", entry, stop_loss, target, 0.72, "Near/above 20-candle breakout zone")
    return None


def pullback(symbol: str, candles: List[dict]) -> Optional[Signal]:
    closes = [c["close"] for c in candles]
    if len(closes) < 30:
        return None

    sma20 = sum(closes[-20:]) / 20
    sma10 = sum(closes[-10:]) / 10
    last_close = closes[-1]

    if sma10 > sma20 and last_close < sma10 * 1.01:
        entry = last_close
        stop_loss = min(c["low"] for c in candles[-7:])
        target = entry + 1.8 * (entry - stop_loss)
        return _base_signal(symbol, "pullback", "BUY", entry, stop_loss, target, 0.66, "Pullback in short-term uptrend")
    return None


def mean_reversion(symbol: str, candles: List[dict]) -> Optional[Signal]:
    closes = [c["close"] for c in candles]
    if len(closes) < 30:
        return None

    sma20 = sum(closes[-20:]) / 20
    last_close = closes[-1]
    deviation = (last_close - sma20) / sma20

    if deviation < -0.03:
        entry = last_close
        stop_loss = min(c["low"] for c in candles[-6:])
        target = sma20
        return _base_signal(symbol, "mean_reversion", "BUY", entry, stop_loss, target, 0.61, "Price stretched below mean; reversion setup")
    return None


STRATEGIES: List[Callable[[str, List[dict]], Optional[Signal]]] = [
    trend_breakout,
    pullback,
    mean_reversion,
]
