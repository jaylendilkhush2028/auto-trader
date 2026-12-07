"""Randomized, leak-safe evaluation of one model design.

Two kinds of randomized date splits, both purged and embargoed:
1. Combinatorial purged CV: the research period is cut into N contiguous blocks; each fold
   tests on a random pair of blocks and trains on the rest (minus purge/embargo).
2. Random walk-forward windows: a random 1-year window is the test, and the model trains
   only on data that ended before it (strictly the past).
The most recent `holdout_days` are never in either; the generator looks at them once.
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd

from ..metrics import max_drawdown, sharpe
from . import engine


def purged_train(T: int, test: np.ndarray, horizon: int, embargo: int) -> np.ndarray:
    """Training mask: not in test, label window (i, i+h] doesn't touch test, not within
    `embargo` days after a test day."""
    cs = np.r_[0, np.cumsum(test.astype(int))]
    i = np.arange(T)
    ahead = cs[np.minimum(i + horizon + 1, T)] - cs[np.minimum(i + 1, T)]
    behind = cs[i] - cs[np.maximum(i - embargo, 0)]
    return (~test) & (ahead == 0) & (behind == 0)


def make_folds(T: int, start: int, rng: np.random.Generator, horizon: int, n_groups=8,
               k_test=2, n_cpcv=4, n_wf=2, wf_len=252, min_train=756, embargo=None):
    embargo = embargo if embargo is not None else max(horizon, 21)
    folds = []
    groups = np.array_split(np.arange(start, T), n_groups)
    combos = list(itertools.combinations(range(n_groups), k_test))
    for ci in rng.choice(len(combos), size=min(n_cpcv, len(combos)), replace=False):
        test = np.zeros(T, bool)
        for g in combos[ci]:
            test[groups[g]] = True
        folds.append(("cpcv", test, purged_train(T, test, horizon, embargo)))
    lo, hi = start + min_train, T - wf_len
    for _ in range(n_wf if hi > lo else 0):
        s = int(rng.integers(lo, hi))
        test = np.zeros(T, bool)
        test[s:s + wf_len] = True
        train = np.arange(T) + horizon < s
        folds.append(("walk_forward", test, train))
    return folds


def _entries(held: np.ndarray) -> int:
    """Round trips started: a symbol going from flat to held (same rule as the backtester)."""
    on = np.abs(held) > 0
    return int((on[1:] & ~on[:-1]).sum() + on[0].sum()) if len(on) else 0


def evaluate(ds: engine.Dataset, p: dict, rng: np.random.Generator, cost_bps: float) -> dict:
    T = len(ds.dates)
    folds = make_folds(T, ds.first_valid, rng, p["horizon"])
    rows = []
    for kind, test, train in folds:
        model = engine.fit(ds, train, p, seed=p["seed"] + len(rows))
        proba = engine.predict(model, ds, test)
        w = engine.to_weights(proba, ds, p)
        net, held = engine.daily_returns(w, ds, cost_bps, test)
        base, _ = engine.daily_returns(np.where(ds.valid, 1.0 / ds.valid.shape[1], 0.0), ds, 0.0, test)
        r = pd.Series(net)
        rows.append({"kind": kind, "start": str(ds.dates[test.argmax()].date()),
                     "sharpe": round(sharpe(r), 3), "max_dd": round(max_drawdown(r), 4),
                     "exposure": round(float(np.abs(held).sum(axis=1).mean()), 3),
                     "trades_per_year": round(_entries(held) * 252 / max(len(held), 1), 1),
                     "buy_hold_sharpe": round(sharpe(pd.Series(base)), 3)})
    sh = np.array([r["sharpe"] for r in rows]) if rows else np.array([0.0])
    return {"folds": rows, "median_sharpe": float(np.median(sh)), "min_sharpe": float(sh.min()),
            "pct_positive": float((sh > 0).mean()),
            "median_buy_hold": float(np.median([r["buy_hold_sharpe"] for r in rows])) if rows else 0.0,
            "trades_per_year": float(np.median([r["trades_per_year"] for r in rows])) if rows else 0.0,
            "mean_exposure": float(np.mean([r["exposure"] for r in rows])) if rows else 0.0}
