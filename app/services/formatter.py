from __future__ import annotations

from typing import List
from app.core.schemas import Signal


def format_daily_shortlist(signals: List[Signal], top_n: int = 5) -> str:
    if not signals:
        return "No qualifying setups today based on current filters."

    ranked = sorted(signals, key=lambda s: (s.confidence, s.rr), reverse=True)[:top_n]

    lines = ["Best to trade (paper):"]
    for idx, s in enumerate(ranked, start=1):
        lines.append(
            f"{idx}. {s.symbol} [{s.strategy}] {s.direction} | Entry {s.entry} | SL {s.stop_loss} | TGT {s.target} | RR {s.rr} | Qty {s.position_size}"
        )

    return "\n".join(lines)
