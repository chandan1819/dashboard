from typing import List, Optional, Literal
from pydantic import BaseModel, Field


class ScanRequest(BaseModel):
    symbols: Optional[List[str]] = Field(default=None, description="Symbols to scan")
    capital: float = Field(default=100000.0, gt=0)
    risk_per_trade_pct: float = Field(default=1.0, gt=0, le=5)
    min_rr: float = Field(default=1.5, gt=0)
    top_n: int = Field(default=5, gt=0, le=20)
    data_mode: Literal["mock", "live", "auto"] = Field(
        default="live", description="mock=generated, live=market feed, auto=live with mock fallback"
    )
    interval: str = Field(default="5m", description="Candlestick interval for live mode (e.g., 5m, 15m, 1h, 1d)")


class Signal(BaseModel):
    symbol: str
    strategy: str
    direction: str
    entry: float
    stop_loss: float
    target: float
    rr: float
    confidence: float
    position_size: int
    risk_amount: float
    note: str = ""
    updated_at: str = ""


class ScanResponse(BaseModel):
    count: int
    signals: List[Signal]
    best_to_trade: str


class HealthResponse(BaseModel):
    status: str
