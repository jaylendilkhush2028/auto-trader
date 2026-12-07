"""Daily OHLCV data. Backtests: yfinance (no keys) or Alpaca. Cached to CSV."""
from __future__ import annotations

from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd

from .config import ROOT, alpaca_keys, has_alpaca_keys, settings

FIELDS = ("open", "high", "low", "close", "volume")


def _cache_path(symbol: str) -> Path:
    d = ROOT / settings()["data"]["cache_dir"]
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{symbol}.csv"


def _fetch_yfinance(symbols: list[str], start: str, _retry: int = 2) -> dict[str, pd.DataFrame]:
    import yfinance as yf

    raw = yf.download(symbols, start=start, auto_adjust=True, progress=False,
                      group_by="ticker", threads=False)
    out = {}
    for s in symbols:
        try:
            df = raw[s] if isinstance(raw.columns, pd.MultiIndex) else raw
        except KeyError:
            continue
        df = df.rename(columns=str.lower)[list(FIELDS)].dropna(how="all")
        df.index = pd.to_datetime(df.index).tz_localize(None).normalize()
        if len(df):
            out[s] = df
    missing = [s for s in symbols if s not in out]
    if missing and _retry > 0:
        import time
        time.sleep(3)
        out.update(_fetch_yfinance(missing, start, _retry - 1))
    return out


def _fetch_alpaca(symbols: list[str], start: str) -> dict[str, pd.DataFrame]:
    from alpaca.data.enums import Adjustment, DataFeed
    from alpaca.data.historical import StockHistoricalDataClient
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame

    key, secret = alpaca_keys()
    client = StockHistoricalDataClient(key, secret)
    req = StockBarsRequest(symbol_or_symbols=symbols, timeframe=TimeFrame.Day,
                           start=datetime.fromisoformat(start), adjustment=Adjustment.ALL,
                           feed=DataFeed.IEX)
    bars = client.get_stock_bars(req).df
    out = {}
    if bars.empty:
        return out
    for s in symbols:
        if s not in bars.index.get_level_values(0):
            continue
        df = bars.xs(s, level=0)[list(FIELDS)]
        df.index = pd.to_datetime(df.index).tz_localize(None).normalize()
        out[s] = df
    return out


def load_bars(symbols: list[str] | None = None, start: str | None = None,
              source: str | None = None, refresh: bool = True) -> dict[str, pd.DataFrame]:
    """Return {symbol: OHLCV DataFrame}. Uses cache, refreshing if stale."""
    cfg = settings()
    symbols = list(symbols or cfg["universe"]["symbols"])
    start = start or cfg["data"]["start"]
    source = source or cfg["data"]["backtest_source"]
    if source == "alpaca" and not has_alpaca_keys():
        source = "yfinance"

    out, stale = {}, []
    today = pd.Timestamp(date.today())
    for s in symbols:
        p = _cache_path(s)
        if p.exists():
            df = pd.read_csv(p, index_col=0, parse_dates=True)
            out[s] = df
            if refresh and (today - df.index[-1]) > timedelta(days=1):
                stale.append(s)
        else:
            stale.append(s)
    if stale:
        fetch = _fetch_alpaca if source == "alpaca" else _fetch_yfinance
        try:
            fresh = fetch(stale, start)
        except Exception as exc:  # network trouble: fall back to cache
            print(f"[data] fetch failed ({exc}); using cache where available")
            fresh = {}
        for s, df in fresh.items():
            df.to_csv(_cache_path(s))
            out[s] = df
    return {s: df.loc[df.index >= pd.Timestamp(start)] for s, df in out.items() if len(df)}


def panel(bars: dict[str, pd.DataFrame], field: str = "close") -> pd.DataFrame:
    """Wide DataFrame (dates x symbols) for one field."""
    return pd.DataFrame({s: df[field] for s, df in bars.items()}).sort_index().ffill()


def latest_bars_alpaca(symbols: list[str], lookback_days: int = 400) -> dict[str, pd.DataFrame]:
    """Recent daily bars for live signal generation."""
    start = (date.today() - timedelta(days=lookback_days)).isoformat()
    if has_alpaca_keys():
        try:
            return _fetch_alpaca(symbols, start)
        except Exception as exc:
            print(f"[data] alpaca fetch failed ({exc}); trying yfinance")
    return _fetch_yfinance(symbols, start)
