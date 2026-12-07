"""Combine approved strategies: allocate capital by how each performs in the current regime."""
from __future__ import annotations

import numpy as np

from .config import settings


def allocate(approved: dict[str, dict], regime: str, live_stats: dict[str, dict] | None = None) -> dict:
    """approved: {name: {"regime_perf": {...}}}. Returns {"weights", "benched", "notes"}."""
    c = settings()["combiner"]
    live_stats = live_stats or {}
    scores, benched, notes = {}, {}, []
    for name, info in approved.items():
        ls = live_stats.get(name, {})
        if ls.get("drawdown", 0) <= -c["bench_if_live_drawdown"]:
            benched[name] = f"live drawdown {ls['drawdown']:.1%}"
            continue
        if ls.get("days", 0) >= c["rolling_window"] and ls.get("rolling_sharpe", 1) < c["bench_if_rolling_sharpe_below"]:
            benched[name] = f"rolling Sharpe {ls['rolling_sharpe']:.2f}"
            continue
        perf = info.get("regime_perf", {}).get(regime, {})
        scores[name] = max(perf.get("sharpe", 0.0), 0.0)

    if not scores:
        return {"weights": {}, "benched": benched, "regime": regime,
                "notes": ["no eligible approved strategies; staying in cash"]}
    if len(approved) < c["min_approved_to_combine"]:
        notes.append(f"fewer than {c['min_approved_to_combine']} approved strategies; equal weight")
        scores = {k: 1.0 for k in scores}
    total = sum(scores.values())
    if total <= 0:
        return {"weights": {k: 0.0 for k in scores}, "benched": benched, "regime": regime,
                "notes": [f"no approved strategy has a positive Sharpe in regime {regime}; cash"]}
    w = {k: v / total for k, v in scores.items()}
    w = _cap(w, c["max_strategy_weight"])
    return {"weights": w, "benched": benched, "regime": regime, "notes": notes}


def _cap(w: dict[str, float], cap: float) -> dict[str, float]:
    """Cap each weight; excess becomes cash (not redistributed above the cap)."""
    w = dict(w)
    for _ in range(10):
        over = {k: v for k, v in w.items() if v > cap + 1e-12}
        if not over:
            break
        excess = sum(v - cap for v in over.values())
        for k in over:
            w[k] = cap
        under = {k: v for k, v in w.items() if v < cap}
        tot = sum(under.values())
        if tot <= 0:
            break
        for k, v in under.items():
            w[k] = v + excess * v / tot
    return {k: float(np.round(v, 4)) for k, v in w.items()}
