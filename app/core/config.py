from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    default_capital: float = 100000.0
    default_risk_per_trade_pct: float = 1.0
    default_min_rr: float = 1.5
    default_top_n: int = 5
    default_data_mode: str = "live"
    default_interval: str = "5m"
    candles: int = 120


settings = Settings()
