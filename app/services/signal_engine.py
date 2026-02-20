from __future__ import annotations

from typing import List
from datetime import datetime, timezone

from app.core.config import settings
from app.core.risk_manager import RiskManager
from app.core.schemas import Signal, ScanRequest
from app.data.symbols import DEFAULT_NSE_SYMBOLS
from app.services.live_data import fetch_live_ohlc
from app.services.mock_data import generate_mock_ohlc
from app.services.strategies import STRATEGIES


def generate_signals(scan: ScanRequest) -> List[Signal]:
    symbols = scan.symbols or DEFAULT_NSE_SYMBOLS
    validated: List[Signal] = []

    for symbol in symbols:
        candles = None
        source = "mock"

        if scan.data_mode in {"live", "auto"}:
            candles = fetch_live_ohlc(symbol=symbol, candles=settings.candles, interval=scan.interval)
            if candles:
                source = "live"

        if candles is None:
            if scan.data_mode == "live":
                # strict live mode: skip symbols with unavailable live candles
                continue
            candles = generate_mock_ohlc(symbol=symbol, candles=settings.candles)
            source = "mock"

        for strategy in STRATEGIES:
            raw = strategy(symbol, candles)
            if not raw:
                continue

            enriched = RiskManager.apply(
                signal=raw,
                capital=scan.capital,
                risk_per_trade_pct=scan.risk_per_trade_pct,
                min_rr=scan.min_rr,
            )
            if enriched:
                enriched.note = f"[{source}] {enriched.note}"
                enriched.updated_at = datetime.now(timezone.utc).isoformat()
                validated.append(enriched)

    validated.sort(key=lambda x: (x.confidence, x.rr), reverse=True)
    return validated
