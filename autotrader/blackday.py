"""Black-day test: replay the strategy's backtest through historic crash days."""
from __future__ import annotations

import pandas as pd

from .config import settings


def run(returns: pd.Series, held: pd.DataFrame | None = None) -> dict:
    cfg = settings()["black_day"]
    events, reasons = [], []
    for ev in cfg["events"]:
        s, e = pd.Timestamp(ev["start"]), pd.Timestamp(ev["end"])
        win = returns.loc[(returns.index >= s) & (returns.index <= e)]
        if win.empty:
            events.append({**ev, "covered": False})
            continue
        worst = float(win.min())
        total = float((1 + win).prod() - 1)
        exposure = float(held.loc[win.index].abs().sum(axis=1).mean()) if held is not None else None
        events.append({**ev, "covered": True, "worst_day": worst, "window_return": total,
                       "worst_date": str(win.idxmin().date()), "avg_exposure": exposure})
        if -worst > cfg["max_single_day_loss"]:
            reasons.append(f"{ev['name']}: lost {-worst:.1%} in one day (> {cfg['max_single_day_loss']:.0%})")
        if -total > cfg["max_window_loss"]:
            reasons.append(f"{ev['name']}: lost {-total:.1%} over the event (> {cfg['max_window_loss']:.0%})")
    covered = sum(1 for e in events if e.get("covered"))
    if covered == 0:
        reasons.append("no crash events covered by the backtest period")
    # worst 5 days of the strategy's whole history, for context
    worst5 = returns.nsmallest(5)
    return {"passed": not reasons, "reasons": reasons, "events": events, "events_covered": covered,
            "worst_days": [{"date": str(d.date()), "return": float(v)} for d, v in worst5.items()]}
