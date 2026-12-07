"""Strategy base class + loader. Each strategy is one .py file in strategies/<stage>/."""
from __future__ import annotations

import importlib.util
import inspect
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from .config import STAGES, STRATEGY_DIR


@dataclass
class MarketData:
    open: pd.DataFrame
    high: pd.DataFrame
    low: pd.DataFrame
    close: pd.DataFrame
    volume: pd.DataFrame

    @classmethod
    def from_bars(cls, bars: dict[str, pd.DataFrame]) -> "MarketData":
        from .data import panel
        return cls(*(panel(bars, f) for f in ("open", "high", "low", "close", "volume")))

    def subset(self, symbols: list[str]) -> "MarketData":
        cols = [s for s in symbols if s in self.close.columns]
        return MarketData(*(getattr(self, f)[cols] for f in ("open", "high", "low", "close", "volume")))


class Strategy:
    """Subclass this. Implement `weights`.

    `weights(data)` returns a DataFrame (dates x symbols) of target portfolio
    weights decided at each day's close. The engine applies them to the NEXT
    day's returns, so there is no look-ahead. Positive = long, negative = short.
    Sum of absolute weights must be <= 1 (no leverage).
    """

    name: str = "unnamed"
    description: str = ""
    source: str = ""            # where the idea came from (paper, blog, book)
    symbols: list[str] = []     # empty = whole universe
    rebalance: str = "daily"    # informational
    params: dict = {}
    # Bar size. "1d" = daily (default). Intraday: "1h", "30m", "15m", "5m", "1m" - then `data` holds
    # bars in New York time (regular hours) and helpers live in autotrader/intraday.py.
    timeframe: str = "1d"
    flat_overnight: bool = True  # intraday only: close everything at the session close (MOC)

    def weights(self, data: MarketData) -> pd.DataFrame:  # pragma: no cover
        raise NotImplementedError

    def target(self, data: MarketData) -> pd.DataFrame:
        w = self.weights(data).reindex(data.close.index).fillna(0.0)
        gross = w.abs().sum(axis=1)
        scale = (1.0 / gross).where(gross > 1.0, 1.0)
        return w.mul(scale, axis=0)

    def meta(self) -> dict:
        return {"name": self.name, "description": self.description, "source": self.source,
                "symbols": self.symbols, "rebalance": self.rebalance, "params": self.params,
                "timeframe": self.timeframe}


def load_file(path: Path) -> Strategy:
    spec = importlib.util.spec_from_file_location(f"strat_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for _, obj in inspect.getmembers(mod, inspect.isclass):
        if issubclass(obj, Strategy) and obj is not Strategy and obj.__module__ == mod.__name__:
            inst = obj()
            inst.name = path.stem  # file name is the strategy id
            inst.file = path
            return inst
    raise ValueError(f"No Strategy subclass in {path}")


def discover(stage: str | None = None) -> list[tuple[str, Strategy]]:
    """Return [(stage, strategy)] for every strategy file."""
    stages = [stage] if stage else list(STAGES)
    found = []
    for st in stages:
        for p in sorted((STRATEGY_DIR / st).glob("*.py")):
            if p.name.startswith("_"):
                continue
            try:
                found.append((st, load_file(p)))
            except Exception as exc:
                print(f"[strategy] failed to load {p}: {exc}")
    return found


def stage_of(name: str) -> str | None:
    for st in STAGES:
        if (STRATEGY_DIR / st / f"{name}.py").exists():
            return st
    return None


def move(name: str, to_stage: str) -> Path:
    src_stage = stage_of(name)
    if src_stage is None:
        raise FileNotFoundError(name)
    src = STRATEGY_DIR / src_stage / f"{name}.py"
    dst = STRATEGY_DIR / to_stage / f"{name}.py"
    dst.parent.mkdir(parents=True, exist_ok=True)
    src.rename(dst)
    return dst
