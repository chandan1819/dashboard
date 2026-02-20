from __future__ import annotations

from app.core.schemas import Signal


class RiskManager:
    @staticmethod
    def compute_rr(entry: float, stop_loss: float, target: float) -> float:
        risk_per_share = abs(entry - stop_loss)
        reward_per_share = abs(target - entry)
        if risk_per_share == 0:
            return 0.0
        return round(reward_per_share / risk_per_share, 2)

    @staticmethod
    def position_size(capital: float, risk_per_trade_pct: float, entry: float, stop_loss: float) -> tuple[int, float]:
        risk_amount = capital * (risk_per_trade_pct / 100)
        per_share_risk = abs(entry - stop_loss)
        if per_share_risk <= 0:
            return 0, round(risk_amount, 2)
        qty = int(risk_amount // per_share_risk)
        return max(qty, 0), round(risk_amount, 2)

    @classmethod
    def apply(cls, signal: Signal, capital: float, risk_per_trade_pct: float, min_rr: float) -> Signal | None:
        rr = cls.compute_rr(signal.entry, signal.stop_loss, signal.target)
        if rr < min_rr:
            return None

        qty, risk_amount = cls.position_size(
            capital=capital,
            risk_per_trade_pct=risk_per_trade_pct,
            entry=signal.entry,
            stop_loss=signal.stop_loss,
        )
        if qty <= 0:
            return None

        signal.rr = rr
        signal.position_size = qty
        signal.risk_amount = risk_amount
        return signal
