from __future__ import annotations

import random
from typing import List, Dict


def generate_mock_ohlc(symbol: str, candles: int = 120) -> List[Dict[str, float]]:
    """Generate deterministic-ish mock OHLC candles per symbol with volume."""
    seed = sum(ord(c) for c in symbol)
    rng = random.Random(seed)

    price = rng.uniform(200, 3000)
    base_volume = rng.uniform(100000, 5000000)
    rows: List[Dict[str, float]] = []

    for _ in range(candles):
        drift = rng.uniform(-0.02, 0.02)
        close = max(1.0, price * (1 + drift))

        high = max(price, close) * (1 + rng.uniform(0.0, 0.01))
        low = min(price, close) * (1 - rng.uniform(0.0, 0.01))
        open_ = price
        
        # Volume varies with price movement
        volume_multiplier = 1 + abs(drift) * 2
        volume = int(base_volume * volume_multiplier * rng.uniform(0.8, 1.2))

        rows.append(
            {
                "open": round(open_, 2),
                "high": round(high, 2),
                "low": round(low, 2),
                "close": round(close, 2),
                "volume": volume,
            }
        )
        price = close

    return rows
