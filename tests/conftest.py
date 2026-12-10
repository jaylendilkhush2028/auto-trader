import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("AUTOTRADER_ML_FAST", "1")  # ML strategies: same logic, tiny training

from autotrader.config import settings  # noqa: E402
from autotrader.strategy import MarketData  # noqa: E402


def synthetic(symbols, start="2010-01-01", end="2026-11-30", seed=1):
    rng = np.random.default_rng(seed)
    idx = pd.bdate_range(start, end)
    n = len(idx)
    frames = {}
    market = rng.normal(0.0003, 0.011, n)
    for k, s in enumerate(symbols):
        r = 0.6 * market + rng.normal(0.0001, 0.008, n)
        close = 100 * np.exp(np.cumsum(r))
        hi = close * (1 + np.abs(rng.normal(0, 0.006, n)))
        lo = close * (1 - np.abs(rng.normal(0, 0.006, n)))
        op = (hi + lo) / 2
        frames[s] = pd.DataFrame({"open": op, "high": hi, "low": lo, "close": close,
                                  "volume": 1e6}, index=idx)
    return frames


@pytest.fixture(scope="session")
def market():
    syms = settings()["universe"]["symbols"]
    return MarketData.from_bars(synthetic(syms))


@pytest.fixture(scope="session")
def wide_market():
    """Universe + every symbol any strategy or backlog idea uses."""
    from autotrader import backlog
    from autotrader.strategy import discover
    syms = set(settings()["universe"]["symbols"])
    for _, s in discover():
        syms |= set(s.symbols)
    for e in backlog.load():
        syms |= set(e["symbols"])
    import random
    from autotrader import sprint_families
    rng = random.Random(0)
    for sampler in sprint_families.SAMPLERS.values():   # a new sprint category's ETFs before any idea is queued
        for _ in range(20):
            syms |= set(sampler(rng)["symbols"])
    return MarketData.from_bars(synthetic(sorted(syms)))
