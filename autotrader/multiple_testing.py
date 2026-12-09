"""Multiple-testing guard: the Deflated Sharpe Ratio (Bailey & Lopez de Prado, 2014).

With hundreds of ideas tested, the best backtest Sharpe will look good by luck alone. The DSR is the
probability that a strategy's true Sharpe is above zero AFTER accounting for how many strategies
were tried, how much their Sharpes varied, the track length, and fat tails. Below 0.95 means the
pass could plausibly be luck. Reference: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2460551

Reported only; it does not gate promotion (that is Jaylen's call).
"""
from __future__ import annotations

import math
from statistics import NormalDist

import numpy as np

EULER = 0.5772156649
N01 = NormalDist()


def expected_max_sharpe(n_trials: int, sr_var: float) -> float:
    """Expected best per-period Sharpe among n_trials strategies with true Sharpe 0."""
    if n_trials < 2 or sr_var <= 0:
        return 0.0
    return math.sqrt(sr_var) * ((1 - EULER) * N01.inv_cdf(1 - 1 / n_trials)
                                + EULER * N01.inv_cdf(1 - 1 / (n_trials * math.e)))


def deflated_sharpe(sr_annual: float, days: int, skew: float, kurt: float,
                    n_trials: int, trial_sharpes_annual: list[float], sr0: float | None = None) -> float:
    """DSR in [0, 1]. Inputs are annualised Sharpes over daily returns; kurt is raw (normal = 3). `sr0` is the
    per-period Sharpe expected from luck, if the caller already worked it out."""
    if days < 30:
        return 0.0
    sr = sr_annual / math.sqrt(252)
    if sr0 is None:
        trials = np.asarray([s for s in trial_sharpes_annual if s is not None and np.isfinite(s)]) / math.sqrt(252)
        sr0 = expected_max_sharpe(n_trials, float(trials.var(ddof=1)) if len(trials) > 1 else 0.0)
    denom = 1 - skew * sr + (kurt - 1) / 4 * sr ** 2
    if denom <= 0:
        return 0.0
    return float(N01.cdf((sr - sr0) * math.sqrt(days - 1) / math.sqrt(denom)))


def _dsr(sr_annual: float, days: int, skew: float, kurt: float, sr0: float) -> float:
    if days < 30:
        return 0.0
    sr = sr_annual / math.sqrt(252)
    denom = 1 - skew * sr + (kurt - 1) / 4 * sr ** 2
    if denom <= 0:
        return 0.0
    return float(N01.cdf((sr - sr0) * math.sqrt(days - 1) / math.sqrt(denom)))


def annotate(pipe: dict, threshold: float = 0.95) -> dict:
    """Write trial count + DSR onto every tested record in pipeline.json. Returns a summary."""
    recs = {k: r for k, r in pipe.get("strategies", {}).items() if r.get("backtest", {}).get("days")}
    sharpes = [r["backtest"].get("sharpe", 0.0) for r in recs.values()]
    # trials outside the live records still count: ideas tested on the MacBook (autotrader/laptop.py; annual
    # Sharpe count/sum/sum of squares) and ideas moved to state/archive (autotrader/archive.py; daily Sharpe sums)
    lap = pipe.get("laptop") or {}
    arch = pipe.get("archive") or {}
    ok = np.asarray([s for s in sharpes if s is not None and np.isfinite(s)], dtype=float)
    n_a = arch.get("count", 0)
    n = len(recs) + lap.get("trials", 0) + n_a
    m = len(ok) + lap.get("trials", 0) + n_a
    total = ok.sum() + lap.get("sharpe_sum", 0.0) + arch.get("sr_sum", 0.0) * math.sqrt(252)
    sq = (ok ** 2).sum() + lap.get("sharpe_sq", 0.0) + arch.get("sr_sumsq", 0.0) * 252
    sr_var = float(max(0.0, sq - total ** 2 / m) / (m - 1) / 252) if m > 1 else 0.0
    sr0 = expected_max_sharpe(n, sr_var)
    flagged = []
    for name, r in recs.items():
        bt = r["backtest"]
        r["dsr"] = round(deflated_sharpe(bt.get("sharpe", 0.0), bt.get("days", 0), bt.get("skew", 0.0) or 0.0,
                                         bt.get("kurtosis", 3.0) or 3.0, n, sharpes, sr0), 4)
        r["trials_at_test"] = r.get("trials_at_test") or n
        passed = r.get("stage") in ("forward_test", "approved") or str(r.get("status", "")).startswith("passed")
        r["luck_flag"] = bool(passed and r["dsr"] < threshold)
        if r["luck_flag"]:
            flagged.append(name)
    out = {"trials": n, "archived_trials": n_a, "sharpe_needed_to_beat_luck": round(sr0 * math.sqrt(252), 2),
           "threshold": threshold, "flagged": flagged}
    pipe["multiple_testing"] = out
    return out
