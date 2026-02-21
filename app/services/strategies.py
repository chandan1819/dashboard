from __future__ import annotations

from typing import Callable, List, Optional
import math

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


def _calculate_rsi(closes: List[float], period: int = 14) -> float:
    """Calculate RSI indicator"""
    if len(closes) < period + 1:
        return 50.0
    
    gains = []
    losses = []
    for i in range(1, len(closes)):
        change = closes[i] - closes[i-1]
        if change > 0:
            gains.append(change)
            losses.append(0)
        else:
            gains.append(0)
            losses.append(abs(change))
    
    avg_gain = sum(gains[-period:]) / period
    avg_loss = sum(losses[-period:]) / period
    
    if avg_loss == 0:
        return 100.0
    
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return round(rsi, 2)


def _calculate_ema(closes: List[float], period: int) -> float:
    """Calculate Exponential Moving Average"""
    if len(closes) < period:
        return sum(closes) / len(closes)
    
    multiplier = 2 / (period + 1)
    ema = sum(closes[:period]) / period
    
    for close in closes[period:]:
        ema = (close - ema) * multiplier + ema
    
    return ema


def _calculate_atr(candles: List[dict], period: int = 14) -> float:
    """Calculate Average True Range for volatility"""
    if len(candles) < period + 1:
        return 0.0
    
    true_ranges = []
    for i in range(1, len(candles)):
        high = candles[i]["high"]
        low = candles[i]["low"]
        prev_close = candles[i-1]["close"]
        
        tr = max(
            high - low,
            abs(high - prev_close),
            abs(low - prev_close)
        )
        true_ranges.append(tr)
    
    return sum(true_ranges[-period:]) / period


def _calculate_volume_sma(candles: List[dict], period: int = 20) -> float:
    """Calculate average volume if available"""
    volumes = [c.get("volume", 0) for c in candles[-period:]]
    if not any(volumes):
        return 0.0
    return sum(volumes) / len(volumes)


def trend_breakout(symbol: str, candles: List[dict]) -> Optional[Signal]:
    """Enhanced breakout strategy with volume and RSI confirmation"""
    if len(candles) < 30:
        return None
    
    closes = [c["close"] for c in candles]
    highs = [c["high"] for c in candles]
    lows = [c["low"] for c in candles]
    last_close = closes[-1]
    
    # 20-period high breakout
    prev_20_high = max(highs[-21:-1])
    
    # RSI should not be overbought
    rsi = _calculate_rsi(closes)
    
    # ATR for dynamic stop loss
    atr = _calculate_atr(candles)
    
    if last_close > prev_20_high * 0.998 and rsi < 75:
        entry = last_close
        # Dynamic stop loss using ATR
        stop_loss = entry - (2 * atr) if atr > 0 else min(lows[-5:])
        # Target based on risk-reward
        target = entry + 2.5 * (entry - stop_loss)
        
        confidence = 0.75
        if rsi > 60 and rsi < 70:
            confidence = 0.80  # Sweet spot RSI
        
        return _base_signal(
            symbol, "trend_breakout", "BUY", entry, stop_loss, target, 
            confidence, f"Breakout above 20-high, RSI:{rsi:.1f}"
        )
    return None


def pullback(symbol: str, candles: List[dict]) -> Optional[Signal]:
    """Enhanced pullback strategy with EMA and RSI"""
    if len(candles) < 50:
        return None

    closes = [c["close"] for c in candles]
    lows = [c["low"] for c in candles]
    last_close = closes[-1]
    
    # EMAs for trend
    ema20 = _calculate_ema(closes, 20)
    ema50 = _calculate_ema(closes, 50)
    
    # RSI for oversold in uptrend
    rsi = _calculate_rsi(closes)
    
    # ATR for stop loss
    atr = _calculate_atr(candles)
    
    # Uptrend: EMA20 > EMA50, price pulled back to EMA20
    if ema20 > ema50 and last_close < ema20 * 1.015 and last_close > ema20 * 0.985:
        if rsi > 35 and rsi < 60:  # Not too oversold, not overbought
            entry = last_close
            stop_loss = entry - (1.5 * atr) if atr > 0 else min(lows[-7:])
            target = entry + 2.0 * (entry - stop_loss)
            
            confidence = 0.70
            if rsi > 40 and rsi < 50:
                confidence = 0.75
            
            return _base_signal(
                symbol, "pullback", "BUY", entry, stop_loss, target,
                confidence, f"Pullback to EMA20 in uptrend, RSI:{rsi:.1f}"
            )
    return None


def mean_reversion(symbol: str, candles: List[dict]) -> Optional[Signal]:
    """Enhanced mean reversion with RSI oversold confirmation"""
    if len(candles) < 30:
        return None

    closes = [c["close"] for c in candles]
    lows = [c["low"] for c in candles]
    last_close = closes[-1]
    
    sma20 = sum(closes[-20:]) / 20
    rsi = _calculate_rsi(closes)
    atr = _calculate_atr(candles)
    
    deviation = (last_close - sma20) / sma20

    # Oversold with RSI confirmation
    if deviation < -0.025 and rsi < 35:
        entry = last_close
        stop_loss = entry - (1.5 * atr) if atr > 0 else min(lows[-6:])
        target = sma20  # Mean reversion target
        
        # Ensure minimum RR
        if (target - entry) / (entry - stop_loss) < 1.5:
            target = entry + 1.5 * (entry - stop_loss)
        
        confidence = 0.65
        if rsi < 30:
            confidence = 0.70  # More oversold = higher confidence
        
        return _base_signal(
            symbol, "mean_reversion", "BUY", entry, stop_loss, target,
            confidence, f"Oversold mean reversion, RSI:{rsi:.1f}"
        )
    return None


def momentum_surge(symbol: str, candles: List[dict]) -> Optional[Signal]:
    """Momentum strategy: strong upward movement with RSI momentum"""
    if len(candles) < 30:
        return None
    
    closes = [c["close"] for c in candles]
    lows = [c["low"] for c in candles]
    last_close = closes[-1]
    
    # Price momentum: 5-day vs 10-day
    sma5 = sum(closes[-5:]) / 5
    sma10 = sum(closes[-10:]) / 10
    
    rsi = _calculate_rsi(closes)
    atr = _calculate_atr(candles)
    
    # Strong momentum: SMA5 significantly above SMA10
    momentum = (sma5 - sma10) / sma10
    
    if momentum > 0.015 and rsi > 55 and rsi < 75:
        entry = last_close
        stop_loss = entry - (2 * atr) if atr > 0 else min(lows[-5:])
        target = entry + 2.5 * (entry - stop_loss)
        
        confidence = 0.72
        if rsi > 60 and rsi < 70:
            confidence = 0.78
        
        return _base_signal(
            symbol, "momentum_surge", "BUY", entry, stop_loss, target,
            confidence, f"Strong momentum, RSI:{rsi:.1f}"
        )
    return None


def support_bounce(symbol: str, candles: List[dict]) -> Optional[Signal]:
    """Support level bounce strategy"""
    if len(candles) < 50:
        return None
    
    closes = [c["close"] for c in candles]
    lows = [c["low"] for c in candles]
    highs = [c["high"] for c in candles]
    last_close = closes[-1]
    
    # Find support: lowest low in last 20 candles
    support = min(lows[-20:])
    
    # Recent low near support
    recent_low = min(lows[-5:])
    
    rsi = _calculate_rsi(closes)
    atr = _calculate_atr(candles)
    
    # Price bouncing from support
    if recent_low < support * 1.01 and last_close > recent_low * 1.005:
        if rsi > 30 and rsi < 55:  # Oversold but recovering
            entry = last_close
            stop_loss = support * 0.995  # Just below support
            
            # Target: recent resistance or 2x risk
            resistance = max(highs[-20:])
            target_resistance = resistance * 0.99
            target_rr = entry + 2.0 * (entry - stop_loss)
            target = min(target_resistance, target_rr)
            
            confidence = 0.68
            if rsi > 35 and rsi < 45:
                confidence = 0.73
            
            return _base_signal(
                symbol, "support_bounce", "BUY", entry, stop_loss, target,
                confidence, f"Bounce from support, RSI:{rsi:.1f}"
            )
    return None


def ema_crossover(symbol: str, candles: List[dict]) -> Optional[Signal]:
    """EMA crossover strategy: Fast EMA crosses above slow EMA"""
    if len(candles) < 50:
        return None
    
    closes = [c["close"] for c in candles]
    lows = [c["low"] for c in candles]
    last_close = closes[-1]
    
    # Calculate EMAs
    ema9 = _calculate_ema(closes, 9)
    ema21 = _calculate_ema(closes, 21)
    
    # Previous EMAs
    ema9_prev = _calculate_ema(closes[:-1], 9)
    ema21_prev = _calculate_ema(closes[:-1], 21)
    
    rsi = _calculate_rsi(closes)
    atr = _calculate_atr(candles)
    
    # Bullish crossover: EMA9 crosses above EMA21
    if ema9_prev <= ema21_prev and ema9 > ema21:
        if rsi > 45 and rsi < 70:  # Not overbought
            entry = last_close
            stop_loss = entry - (2 * atr) if atr > 0 else min(lows[-7:])
            target = entry + 2.5 * (entry - stop_loss)
            
            confidence = 0.74
            if rsi > 50 and rsi < 65:
                confidence = 0.79
            
            return _base_signal(
                symbol, "ema_crossover", "BUY", entry, stop_loss, target,
                confidence, f"EMA9 crossed above EMA21, RSI:{rsi:.1f}"
            )
    return None


STRATEGIES: List[Callable[[str, List[dict]], Optional[Signal]]] = [
    trend_breakout,
    momentum_surge,
    ema_crossover,
    pullback,
    support_bounce,
    mean_reversion,
]
