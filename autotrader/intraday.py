"""Intraday timeframe (hourly and minute bars).

A strategy opts in with `timeframe = "1h"` (or "30m", "15m", "5m", "1m"). Everything else in the
pipeline stays daily: the intraday engine below turns bar-by-bar P&L into one net return per trading
day, so Sharpe, drawdown, the Monte Carlo, the black-day test and the forward-test checks all use the
same daily numbers and the same pass thresholds as every daily strategy. (Sharpe on daily-summed
returns is annualised with sqrt(252), which is correct; annualising bar returns with sqrt(bars per
year) overstates Sharpe when intraday returns are autocorrelated, so the bar-level figure is
reported for information only.)

Execution model (stricter than the daily engine, because intraday edges are small):
- weights decided at the close of bar t are filled at the OPEN of bar t+1;
- the gap between a bar's close and the next bar's open is earned by the position you held before
  the fill, so overnight gaps hit whatever you carried overnight;
- `flat_overnight = True` (the default for intraday strategies) closes everything at the session's
  closing price (a market-on-close order, which is placed before 15:50 so no look-ahead) and starts
  each day flat;
- every fill pays commission + half the bid/ask spread + slippage + regulatory fees, per symbol tier
  (config: intraday.costs). Results at 2x costs are reported as a stress check.

Data: Alpaca (years of minute bars, SIP feed, free if the request ends 15+ minutes ago) when the
ALPACA keys exist; otherwise Yahoo Finance, which only serves ~730 days of hourly bars, 60 days of
5-30 minute bars and 7 days of 1-minute bars. Bars are cached and merged, so the history grows by
itself on every run.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from .backtest import BacktestResult, extract_trades
from .config import ROOT, alpaca_keys, has_alpaca_keys, settings
from .metrics import TRADING_DAYS, summarize
from .strategy import MarketData, Strategy

MINUTES = {"1m": 1, "5m": 5, "15m": 15, "30m": 30, "1h": 60}
SESSION_MINUTES = 390                      # 09:30-16:00 New York
FIELDS = ("open", "high", "low", "close", "volume")
YAHOO_INTERVAL = {"1m": "1m", "5m": "5m", "15m": "15m", "30m": "30m", "1h": "60m"}
YAHOO_PERIOD = {"1m": "7d", "5m": "60d", "15m": "60d", "30m": "60d", "1h": "730d"}


# ---------------------------------------------------------------- helpers
def timeframe_of(strategy) -> str:
    return getattr(strategy, "timeframe", "1d") or "1d"


def is_intraday(strategy) -> bool:
    return timeframe_of(strategy) in MINUTES


def bars_per_day(tf: str) -> int:
    return int(np.ceil(SESSION_MINUTES / MINUTES[tf]))


def cfg() -> dict:
    return settings().get("intraday", {})


def session_dates(index: pd.DatetimeIndex) -> pd.Index:
    return index.normalize()


def last_bar_mask(index: pd.DatetimeIndex) -> np.ndarray:
    """True on the final bar of each session (half days too). The very last bar in the data only
    counts as final if it ends at 16:00, because during a live session the latest bar is not the
    day's last one."""
    d = index.normalize()
    out = np.zeros(len(index), dtype=bool)
    if len(index) > 1:
        out[:-1] = d[1:] != d[:-1]
    if len(index):
        step = (index[-1] - index[-2]) if len(index) > 1 and d[-1] == d[-2] else pd.Timedelta(minutes=1)
        end = index[-1] + min(step, pd.Timedelta(minutes=60))
        out[-1] = end.hour * 60 + end.minute >= 960 or end.normalize() > d[-1]
    return out


def first_bar_mask(index: pd.DatetimeIndex) -> np.ndarray:
    d = index.normalize()
    out = np.zeros(len(index), dtype=bool)
    if len(index):
        out[0] = True
        out[1:] = d[1:] != d[:-1]
    return out


def minute_of_day(index: pd.DatetimeIndex) -> pd.Series:
    """Bar START time as minutes after midnight New York (09:30 = 570)."""
    return pd.Series(index.hour * 60 + index.minute, index=index)


def session_open(data: MarketData) -> pd.DataFrame:
    """Today's 09:30 opening price, on every bar of the day."""
    o = data.open
    return o.groupby(session_dates(o.index)).transform("first")


def prev_session_close(data: MarketData) -> pd.DataFrame:
    """Yesterday's closing price, on every bar of today."""
    c = data.close
    daily = c.groupby(session_dates(c.index)).last()
    prev = daily.shift(1)
    return prev.reindex(session_dates(c.index)).set_axis(c.index)


def daily_closes(data: MarketData) -> pd.DataFrame:
    return data.close.groupby(session_dates(data.close.index)).last()


def vwap(data: MarketData) -> pd.DataFrame:
    """Session VWAP up to and including each bar (typical price x volume, regular hours only)."""
    tp = (data.high + data.low + data.close) / 3
    v = data.volume.fillna(0)
    key = session_dates(tp.index)
    num = (tp * v).groupby(key).cumsum()
    den = v.groupby(key).cumsum()
    return (num / den.replace(0, np.nan)).fillna(data.close)


def intraday_target(strategy: Strategy, data: MarketData) -> pd.DataFrame:
    """Strategy weights, capped at gross 1, and forced flat on the last bar if flat_overnight."""
    w = strategy.target(data)
    if getattr(strategy, "flat_overnight", True):
        w.loc[last_bar_mask(w.index)] = 0.0
    return w


def looks_ahead(strategy: Strategy, data: MarketData, sessions: int = 60) -> bool:
    """True if the strategy's weights change when later bars are hidden, i.e. a weight decided at a bar's close
    used bars that came after it. Checked on the last `sessions` sessions with the data cut at three times of
    the day (morning, midday, afternoon), so a rule that only peeks within the session is caught too.
    2026-12-10: a stretched momentum_last hold window (backtested 2026-12-09 before its fix) traded the morning
    in the direction of the noon move and showed Sharpe 5.9 / 517% a year; this check now rejects that kind
    of bug in any intraday rule, whatever generated it."""
    if strategy.symbols:
        data = data.subset(strategy.symbols)
    idx = data.close.index
    days = pd.Index(session_dates(idx)).unique()
    if len(days) < 3:
        return False
    keep = session_dates(idx) >= days[-min(sessions, len(days))]
    sub = MarketData(*(getattr(data, f).loc[keep] for f in ("open", "high", "low", "close", "volume")))
    sidx = sub.close.index
    full = intraday_target(strategy, sub)
    day_pos = np.flatnonzero(session_dates(sidx) == days[-2])   # a full session, with one after it
    for frac in (0.25, 0.5, 0.75):
        cut = sidx[day_pos[int(len(day_pos) * frac)]]
        part = intraday_target(strategy, MarketData(*(getattr(sub, f).loc[:cut]
                                                      for f in ("open", "high", "low", "close", "volume"))))
        a, b = full.loc[:cut].iloc[:-1], part.reindex(columns=full.columns).iloc[:-1]
        if a.shape != b.shape or not np.allclose(a.values, b.values, equal_nan=True, atol=1e-9):
            return True
    return False


def cost_bps(symbol: str, mult: float = 1.0) -> float:
    """One-way cost of a fill in basis points of traded value."""
    c = cfg().get("costs", {})
    tier = "tier1" if symbol in c.get("tier1_symbols", []) else "tier2"
    t = c.get(tier, {"half_spread_bps": 1.5, "slippage_bps": 2.0})
    one_way = (c.get("commission_bps", 0.0) + t["half_spread_bps"] + t["slippage_bps"]
               + c.get("regulatory_bps", 0.0) / 2)        # SEC/FINRA fees only on sells: halve
    return one_way * mult


# ---------------------------------------------------------------- engine
def simulate(strategy: Strategy, data: MarketData, cost_mult: float = 1.0) -> dict:
    """Bar-by-bar simulation. Returns net bar returns plus the pieces the reports need."""
    if strategy.symbols:
        data = data.subset(strategy.symbols)
    w = intraday_target(strategy, data)
    cols = list(w.columns)
    c = data.close[cols].ffill()
    o = data.open[cols].fillna(c)
    flat = getattr(strategy, "flat_overnight", True)
    last = last_bar_mask(w.index)
    prev_last = np.r_[False, last[:-1]]

    gap = (o / c.shift(1) - 1).fillna(0.0)           # previous close -> this bar's open
    intra = (c / o - 1).fillna(0.0)                  # this bar's open -> close
    e = w.shift(1).fillna(0.0)                       # held open->close (filled at this bar's open)
    h = w.shift(2).fillna(0.0)                       # held through the gap into this bar
    if flat:
        h.loc[prev_last] = 0.0                       # closed at yesterday's close (MOC)
    gross = (h * gap + e * intra).sum(axis=1)
    traded = (e - h).abs()                           # fills at this bar's open
    if flat:
        traded = traded + (w - e).abs().mul(last, axis=0)   # MOC fill at the session close
    bps = pd.Series({s: cost_bps(s, cost_mult) for s in cols})
    costs = traded.mul(bps, axis=1).sum(axis=1) / 1e4
    net = gross - costs
    return {"net": net, "gross": gross, "held": e, "turnover": traded.sum(axis=1), "costs": costs,
            "rets": (c / c.shift(1) - 1).fillna(0.0), "bps": float(bps.mean())}


def to_daily(bar_returns: pd.Series) -> pd.Series:
    """Compound bar returns into one return per session (index = session date)."""
    return (1 + bar_returns).groupby(session_dates(bar_returns.index)).prod() - 1


def run(strategy: Strategy, data: MarketData | None = None) -> BacktestResult:
    """Intraday backtest with the same result shape as backtest.run (daily returns)."""
    tf = timeframe_of(strategy)
    if data is None:
        data = load_market(strategy)
    sim = simulate(strategy, data)
    net, held = sim["net"], sim["held"]
    active = held.abs().sum(axis=1) > 0
    if active.any():
        first_day = held.index[active.argmax()].normalize()
        keep = held.index.normalize() >= first_day
        net, held = net[keep], held[keep]
        sim = {k: (v[keep] if isinstance(v, (pd.Series, pd.DataFrame)) else v) for k, v in sim.items()}
    daily = to_daily(net)
    key = session_dates(held.index)
    held_daily = held.groupby(key).mean()            # average exposure per day (black-day report)
    turnover_daily = sim["turnover"].groupby(key).sum()
    trades = extract_trades(held, sim["rets"].loc[held.index], sim["bps"])
    if len(trades):
        trades["days"] = (trades["days"] / bars_per_day(tf)).round(3)   # bars -> trading days
    stats = summarize(daily, trades)
    stress = to_daily(simulate(strategy, data, cost_mult=2.0)["net"].loc[net.index])
    bar_sd = net.std()
    stats.update({
        "timeframe": tf,
        "bars": int(len(net)),
        "bar_sharpe": float(np.sqrt(TRADING_DAYS * bars_per_day(tf)) * net.mean() / bar_sd) if bar_sd > 0 else 0.0,
        "sharpe_2x_costs": summarize(stress)["sharpe"],
        "cost_bps_one_way": round(sim["bps"], 2),
        "annual_cost_drag": float(sim["costs"].groupby(key).sum().mean() * TRADING_DAYS),
        "trades_per_day": float(len(trades) / max(len(daily), 1)),
        "data_from": str(net.index[0].date()) if len(net) else None,
        "looks_ahead": bool(looks_ahead(strategy, data)),
    })
    return BacktestResult(daily, held_daily, trades, turnover_daily, stats)


# ---------------------------------------------------------------- data
def _cache_path(symbol: str, tf: str) -> Path:
    d = ROOT / settings()["data"]["cache_dir"] / f"intraday_{tf}"
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{symbol}.csv.gz"


def regular_hours(df: pd.DataFrame, tf: str) -> pd.DataFrame:
    """Keep bars that start inside 09:30-16:00 New York. Index must be naive New York time."""
    m = df.index.hour * 60 + df.index.minute
    return df[(m >= 570) & (m < 960)]


def _to_ny(index) -> pd.DatetimeIndex:
    idx = pd.to_datetime(index)
    if idx.tz is None:
        idx = idx.tz_localize("UTC")
    return idx.tz_convert("America/New_York").tz_localize(None)


def resample_session(df: pd.DataFrame, tf: str) -> pd.DataFrame:
    """Re-bucket finer bars into `tf` bars anchored at 09:30 (so hourly bars are 9:30, 10:30, ...)."""
    if df.empty:
        return df
    rule = f"{MINUTES[tf]}min"
    out = []
    for day, g in df.groupby(df.index.normalize()):
        r = g.resample(rule, origin=day + pd.Timedelta(minutes=570), label="left", closed="left").agg(
            {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"})
        out.append(r.dropna(subset=["close"]))
    return pd.concat(out) if out else df


def _fetch_yahoo(symbols: list[str], tf: str, period: str | None = None) -> dict[str, pd.DataFrame]:
    import yfinance as yf
    raw = yf.download(symbols, period=period or YAHOO_PERIOD[tf], interval=YAHOO_INTERVAL[tf],
                      auto_adjust=True, progress=False, group_by="ticker", threads=False, prepost=False)
    out = {}
    for s in symbols:
        try:
            df = raw[s] if isinstance(raw.columns, pd.MultiIndex) else raw
        except KeyError:
            continue
        df = df.rename(columns=str.lower)[list(FIELDS)].dropna(subset=["close"])
        if df.empty:
            continue
        df.index = _to_ny(df.index)
        out[s] = regular_hours(df, tf)
    return out


def _fetch_alpaca(symbols: list[str], tf: str, start: datetime, end: datetime | None = None,
                  feed: str = "sip") -> dict[str, pd.DataFrame]:
    from alpaca.data.enums import Adjustment, DataFeed
    from alpaca.data.historical import StockHistoricalDataClient
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame, TimeFrameUnit

    base = 30 if tf == "1h" else MINUTES[tf]          # hourly is built from 30-min bars anchored at 9:30
    key, secret = alpaca_keys()
    client = StockHistoricalDataClient(key, secret)
    # free plan: SIP (all US exchanges) is allowed for requests ending 15+ minutes ago
    end = end or (datetime.now(timezone.utc) - timedelta(minutes=16))
    req = StockBarsRequest(symbol_or_symbols=symbols, timeframe=TimeFrame(base, TimeFrameUnit.Minute),
                           start=start, end=end, adjustment=Adjustment.ALL,
                           feed=DataFeed.SIP if feed == "sip" else DataFeed.IEX)
    bars = client.get_stock_bars(req).df
    out = {}
    if bars.empty:
        return out
    for s in symbols:
        if s not in bars.index.get_level_values(0):
            continue
        df = bars.xs(s, level=0)[list(FIELDS)]
        df.index = _to_ny(df.index)
        df = regular_hours(df, tf)
        out[s] = resample_session(df, tf) if base != MINUTES[tf] else df
    return out


def load_bars(symbols: list[str], tf: str, refresh: bool = True) -> dict[str, pd.DataFrame]:
    """{symbol: intraday OHLCV} in New York time, regular hours. Cached and merged across runs."""
    c = cfg()
    start = pd.Timestamp(c.get("start", "2016-01-01"))
    out, fresh = {}, {}
    cached = {}
    for s in symbols:
        p = _cache_path(s, tf)
        if p.exists():
            cached[s] = pd.read_csv(p, index_col=0, parse_dates=True)
    if refresh:
        try:
            if has_alpaca_keys():
                for s in symbols:   # one symbol at a time keeps memory small for minute bars
                    # backfill from `start` once (e.g. the cache only holds Yahoo's short window),
                    # then only fetch the last few days on later runs
                    mark = _cache_path(s, tf).with_suffix(".alpaca_backfilled")
                    since = (cached[s].index[-1] - pd.Timedelta(days=3)
                             if s in cached and mark.exists() else start)
                    try:
                        got = _fetch_alpaca([s], tf, since.tz_localize("America/New_York").to_pydatetime())
                    except Exception as exc:
                        print(f"[intraday] alpaca SIP fetch failed for {s} ({exc}); trying IEX")
                        got = _fetch_alpaca([s], tf, since.tz_localize("America/New_York").to_pydatetime(),
                                            feed="iex")
                    fresh.update(got)
                    if got.get(s) is not None and len(got[s]):
                        mark.touch()
            else:
                fresh = _fetch_yahoo(symbols, tf)
        except Exception as exc:
            print(f"[intraday] fetch failed ({exc}); using cache where available")
    for s in symbols:
        parts = [x for x in (cached.get(s), fresh.get(s)) if x is not None and len(x)]
        if not parts:
            continue
        df = pd.concat(parts)
        df = df[~df.index.duplicated(keep="last")].sort_index()
        if s in fresh:
            df.to_csv(_cache_path(s, tf))
        out[s] = df.loc[df.index >= start]
    return out


_MARKETS: dict = {}  # (symbols, timeframe) -> MarketData, filled once per pipeline run (see preload)


def load_market(strategy: Strategy) -> MarketData:
    syms = list(strategy.symbols) or list(settings()["universe"]["symbols"])
    key = (tuple(syms), timeframe_of(strategy))
    if key in _MARKETS:
        return _MARKETS[key]
    bars = load_bars(syms, timeframe_of(strategy))
    if not bars:
        raise RuntimeError(f"no {timeframe_of(strategy)} bars available for {syms}")
    _MARKETS[key] = MarketData.from_bars(bars)
    return _MARKETS[key]


def preload(strategies: list) -> int:
    """Fetch and cache the bars every intraday strategy needs, one (symbols, bar size) at a time, BEFORE the
    parallel workers start. Workers then read the shared copy and never write the CSV cache at the same time."""
    n = 0
    for s in strategies:
        if is_intraday(s):
            try:
                load_market(s)
                n += 1
            except Exception as exc:  # the strategy's own test reports the problem
                print(f"[intraday] no bars for {s.name}: {exc}")
    return len(_MARKETS)


def latest_bars(symbols: list[str], tf: str, days: int = 40) -> dict[str, pd.DataFrame]:
    """Recent bars for live signals. Alpaca IEX (free real-time) with keys, else Yahoo (~15 min delayed)."""
    if has_alpaca_keys():
        try:
            start = datetime.now(timezone.utc) - timedelta(days=days)
            return _fetch_alpaca(symbols, tf, start, end=datetime.now(timezone.utc), feed="iex")
        except Exception as exc:
            print(f"[intraday] alpaca live fetch failed ({exc}); trying Yahoo")
    period = YAHOO_PERIOD[tf] if tf == "1m" else f"{min(days, 59)}d"
    return _fetch_yahoo(symbols, tf, period=period)
