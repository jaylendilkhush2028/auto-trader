"""Monte Carlo robustness: block-bootstrap daily returns + reshuffle trade order."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .config import settings


def _max_dd(paths: np.ndarray) -> np.ndarray:
    eq = np.cumprod(1 + paths, axis=1)
    peak = np.maximum.accumulate(eq, axis=1)
    return (eq / peak - 1).min(axis=1)


def run(returns: pd.Series, trades: pd.DataFrame | None = None, seed: int = 7) -> dict:
    cfg = settings()["monte_carlo"]
    n_sims, block = cfg["simulations"], cfg["block_size"]
    r = returns.dropna().values
    rng = np.random.default_rng(seed)
    n = len(r)
    if n < block * 4:
        return {"error": "not enough data", "passed": False}
    n_blocks = int(np.ceil(n / block))
    starts = rng.integers(0, n - block, size=(n_sims, n_blocks))
    idx = (starts[:, :, None] + np.arange(block)[None, None, :]).reshape(n_sims, -1)[:, :n]
    paths = r[idx]
    totals = np.prod(1 + paths, axis=1) - 1
    dds = _max_dd(paths)

    out = {
        "simulations": n_sims,
        "profitable_pct": float((totals > 0).mean()),
        "within_dd_pct": float((-dds <= cfg["pass"]["max_drawdown"]).mean()),
        "return_p5": float(np.percentile(totals, 5)),
        "return_p50": float(np.percentile(totals, 50)),
        "return_p95": float(np.percentile(totals, 95)),
        "dd_p50": float(np.percentile(dds, 50)),
        "dd_p95": float(np.percentile(dds, 5)),   # 95th-worst drawdown
        "fan": _fan(paths),
    }
    # trade-order shuffle: same trades, different sequence -> drawdown risk
    if trades is not None and len(trades) > 10:
        tr = trades["return"].values
        sh = np.array([rng.permutation(tr) for _ in range(min(n_sims, 500))])
        tdd = _max_dd(sh)
        out["trade_shuffle_dd_p95"] = float(np.percentile(tdd, 5))
    p = cfg["pass"]
    reasons = []
    if out["profitable_pct"] < p["min_profitable_pct"]:
        reasons.append(f"only {out['profitable_pct']:.0%} of simulations profitable (< {p['min_profitable_pct']:.0%})")
    if out["within_dd_pct"] < p["min_within_dd_pct"]:
        reasons.append(f"only {out['within_dd_pct']:.0%} of simulations stayed within {p['max_drawdown']:.0%} drawdown")
    out["passed"] = not reasons
    out["reasons"] = reasons
    return out


def _fan(paths: np.ndarray, points: int = 60) -> dict:
    eq = np.cumprod(1 + paths, axis=1)
    step = max(1, eq.shape[1] // points)
    eq = eq[:, ::step]
    return {q: np.round(np.percentile(eq, int(q[1:]), axis=0), 4).tolist()
            for q in ("p5", "p25", "p50", "p75", "p95")}
