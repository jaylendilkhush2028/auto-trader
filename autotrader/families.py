"""Reusable strategy families for the research backlog (research/backlog.jsonl).

Every backlog idea is one family (a published trading rule) applied to a set of ETFs with the
paper's own settings, plus optional overlays (vol targeting, market trend filter). A backlog
idea becomes a tiny candidate file that subclasses `BacklogStrategy`, so it goes through exactly
the same pipeline as a hand-written strategy.

Rules every family follows:
- Only data up to and including close t decides the weight held over t+1 (no .shift(-n)).
- Sum of |weights| <= 1 per day. Per-asset signals are split equally across the symbols.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .indicators import days_to_month_end, hold_until, next_trading_day, rsi
from .strategy import MarketData, Strategy

FAMILIES: dict[str, callable] = {}


def family(fn):
    FAMILIES[fn.__name__] = fn
    return fn


# ---------------------------------------------------------------- helpers

def _sma(x, n):
    return x.rolling(n, min_periods=n).mean()


def _ret(c, n, skip=0):
    return c.shift(skip) / c.shift(n) - 1


def _vol(c, n=20):
    return c.pct_change().rolling(n, min_periods=n).std() * np.sqrt(252)


def _atr(d: MarketData, n=14):
    pc = d.close.shift(1)
    tr = np.maximum(d.high - d.low, np.maximum((d.high - pc).abs(), (d.low - pc).abs()))
    return tr.rolling(n, min_periods=n).mean()


def _equal(sig: pd.DataFrame) -> pd.DataFrame:
    return sig.astype(float).fillna(0.0) / max(sig.shape[1], 1)


def _period_end(index: pd.DatetimeIndex, freq: str) -> pd.Series:
    """True on the last trading day of each period ('M' month, 'W' week, 'D' every day)."""
    if freq == "D":
        return pd.Series(True, index=index)
    if freq == "M":
        return days_to_month_end(index) == 0
    nxt = next_trading_day(index)
    return pd.Series(nxt.to_period(freq) != index.to_period(freq), index=index)


def _rebalance(w: pd.DataFrame, freq: str) -> pd.DataFrame:
    """Keep weights only on rebalance days and hold them in between."""
    if freq == "D":
        return w
    m = _period_end(w.index, freq)
    return w.where(m, np.nan).ffill().fillna(0.0)


def _top_k(score: pd.DataFrame, k: int, ascending=False) -> pd.DataFrame:
    rk = score.rank(axis=1, ascending=ascending, method="first")
    return (rk <= k) & score.notna()


def _mom13612(c: pd.DataFrame) -> pd.DataFrame:
    """Keller's 13612W momentum (weights recent months more)."""
    return (12 * _ret(c, 21) + 4 * _ret(c, 63) + 2 * _ret(c, 126) + _ret(c, 252)) / 4


def _split(d: MarketData, risky: list[str], safe: list[str]):
    r = [s for s in risky if s in d.close.columns]
    s = [x for x in safe if x in d.close.columns]
    return r, s


def _first_day_index(index: pd.DatetimeIndex) -> pd.Series:
    """1 on the first trading day of each month, 2 on the second, ..."""
    return pd.Series(1, index=index).groupby(index.to_period("M")).cumcount() + 1


# ---------------------------------------------------------------- trend (per asset)

@family
def sma_trend(d, n=200, freq="D"):
    return _rebalance(_equal(d.close > _sma(d.close, n)), freq)


@family
def sma_cross(d, fast=50, slow=200):
    return _equal(_sma(d.close, fast) > _sma(d.close, slow))


@family
def sma_band(d, n=200, band=0.02):
    s = _sma(d.close, n)
    return _equal(hold_until(d.close > s * (1 + band), d.close < s * (1 - band)))


@family
def tsmom(d, n=252, skip=0, freq="M"):
    return _rebalance(_equal(_ret(d.close, n, skip) > 0), freq)


@family
def trend_ensemble(d, lookbacks=(21, 63, 126, 252), freq="W"):
    sig = sum((_ret(d.close, n) > 0).astype(float) for n in lookbacks) / len(lookbacks)
    return _rebalance(_equal(sig), freq)


@family
def donchian(d, entry=55, exit=20):
    c = d.close
    hi, lo = c.rolling(entry).max().shift(1), c.rolling(exit).min().shift(1)
    return _equal(hold_until(c > hi, c < lo))


@family
def bollinger_breakout(d, n=20, k=2.0):
    m, sd = _sma(d.close, n), d.close.rolling(n).std()
    return _equal(hold_until(d.close > m + k * sd, d.close < m))


@family
def keltner_breakout(d, n=20, k=2.0):
    e = d.close.ewm(span=n, adjust=False).mean()
    return _equal(hold_until(d.close > e + k * _atr(d, n), d.close < e))


@family
def macd_trend(d, fast=12, slow=26, sig=9):
    macd = d.close.ewm(span=fast, adjust=False).mean() - d.close.ewm(span=slow, adjust=False).mean()
    return _equal((macd > macd.ewm(span=sig, adjust=False).mean()) & (macd > 0))


@family
def regression_trend(d, n=90, min_r2=0.5):
    """Clenow-style: positive log-price regression slope with a good fit."""
    y = np.log(d.close)
    t = pd.Series(np.arange(len(y), dtype=float), index=y.index)
    mt, my = t.rolling(n).mean(), y.rolling(n).mean()
    cov = y.mul(t, axis=0).rolling(n).mean().sub(my.mul(mt, axis=0))
    vt = (t * t).rolling(n).mean() - mt * mt
    vy = (y * y).rolling(n).mean() - my * my
    slope = cov.div(vt, axis=0)
    r2 = cov.pow(2).div(vt, axis=0) / vy
    return _equal((slope > 0) & (r2 > min_r2))


@family
def efficiency_trend(d, n=20, thr=0.3):
    ch = d.close - d.close.shift(n)
    path = d.close.diff().abs().rolling(n).sum()
    er = ch / path
    return _equal(hold_until(er > thr, er < 0))


@family
def drawdown_control(d, n=252, max_dd=0.10, reentry=50):
    c = d.close
    dd = c / c.rolling(n, min_periods=20).max() - 1
    out = hold_until(dd < -max_dd, c > _sma(c, reentry))
    return _equal(1 - out)


@family
def channel_position(d, n=126):
    lo, hi = d.close.rolling(n).min(), d.close.rolling(n).max()
    pos = ((d.close - lo) / (hi - lo)).clip(0, 1)
    return _rebalance(_equal((pos > 0.5) * pos), "W")


# ---------------------------------------------------------------- mean reversion (per asset)

def _trend_ok(d, n):
    return d.close > _sma(d.close, n) if n else pd.DataFrame(True, index=d.close.index, columns=d.close.columns)


@family
def rsi_reversion(d, n=2, entry=10, exit=70, max_hold=10, trend=200):
    r = rsi(d.close, n)
    return _equal(hold_until((r < entry) & _trend_ok(d, trend), r > exit, max_hold))


@family
def cumulative_rsi(d, n=2, days=2, entry=35, exit=65, max_hold=10, trend=200):
    r = rsi(d.close, n)
    cr = r.rolling(days).sum()
    return _equal(hold_until((cr < entry) & _trend_ok(d, trend), r > exit, max_hold))


@family
def ibs_reversion(d, entry=0.2, exit=0.8, max_hold=5, trend=0):
    ibs = (d.close - d.low) / (d.high - d.low).replace(0, np.nan)
    return _equal(hold_until((ibs < entry) & _trend_ok(d, trend), ibs > exit, max_hold))


@family
def ibs_rsi_combo(d, ibs_entry=0.25, rsi_entry=25, max_hold=5, trend=200):
    ibs = (d.close - d.low) / (d.high - d.low).replace(0, np.nan)
    r = rsi(d.close, 2)
    return _equal(hold_until((ibs < ibs_entry) & (r < rsi_entry) & _trend_ok(d, trend),
                             (ibs > 0.75) | (r > 70), max_hold))


@family
def pctb_reversion(d, n=20, k=2.0, days=3, entry=0.2, exit=0.8, max_hold=10, trend=200):
    m, sd = _sma(d.close, n), d.close.rolling(n).std()
    pb = (d.close - (m - k * sd)) / (2 * k * sd)
    low_run = (pb < entry).astype(int).rolling(days).sum() == days
    return _equal(hold_until(low_run & _trend_ok(d, trend), pb > exit, max_hold))


@family
def double_seven(d, n=7, trend=200, max_hold=15):
    c = d.close
    return _equal(hold_until((c <= c.rolling(n).min()) & _trend_ok(d, trend), c >= c.rolling(n).max(), max_hold))


@family
def three_day_lows(d, trend=200, max_hold=10):
    """Connors 3-day high/low: three lower highs and lower lows, above the 200-day."""
    lh = (d.high < d.high.shift(1)) & (d.high.shift(1) < d.high.shift(2)) & (d.high.shift(2) < d.high.shift(3))
    ll = (d.low < d.low.shift(1)) & (d.low.shift(1) < d.low.shift(2)) & (d.low.shift(2) < d.low.shift(3))
    entry = lh & ll & _trend_ok(d, trend) & (d.close < _sma(d.close, 5))
    return _equal(hold_until(entry, d.close > _sma(d.close, 5), max_hold))


@family
def down_streak(d, k=3, trend=200, max_hold=5):
    dn = (d.close < d.close.shift(1)).astype(int).rolling(k).sum() == k
    return _equal(hold_until(dn & _trend_ok(d, trend), d.close > d.close.shift(1), max_hold))


@family
def zscore_reversion(d, n=10, entry=1.5, max_hold=10, trend=200):
    z = (d.close - _sma(d.close, n)) / d.close.rolling(n).std()
    return _equal(hold_until((z < -entry) & _trend_ok(d, trend), z > 0, max_hold))


@family
def williams_r(d, n=10, entry=-90, exit=-30, max_hold=10, trend=200):
    hh, ll = d.high.rolling(n).max(), d.low.rolling(n).min()
    wr = -100 * (hh - d.close) / (hh - ll).replace(0, np.nan)
    return _equal(hold_until((wr < entry) & _trend_ok(d, trend), wr > exit, max_hold))


@family
def stochastic_reversion(d, n=14, entry=10, exit=60, max_hold=10, trend=200):
    hh, ll = d.high.rolling(n).max(), d.low.rolling(n).min()
    k = 100 * (d.close - ll) / (hh - ll).replace(0, np.nan)
    return _equal(hold_until((k < entry) & _trend_ok(d, trend), k > exit, max_hold))


@family
def pullback_in_trend(d, n=10, drop=0.05, trend=200, max_hold=15):
    c = d.close
    dd = c / c.rolling(n).max() - 1
    return _equal(hold_until((dd < -drop) & _trend_ok(d, trend), c >= c.rolling(n).max().shift(1), max_hold))


@family
def lower_band_touch(d, n=20, k=2.0, trend=0, max_hold=10):
    m, sd = _sma(d.close, n), d.close.rolling(n).std()
    return _equal(hold_until((d.close < m - k * sd) & _trend_ok(d, trend), d.close > m, max_hold))


@family
def capitulation(d, sigma=2.0, vol_mult=1.5, hold=5):
    r = d.close.pct_change()
    sd = r.rolling(60).std()
    v = d.volume / d.volume.rolling(50).mean()
    entry = (r < -sigma * sd) & (v > vol_mult)
    return _equal(hold_until(entry, pd.DataFrame(False, index=r.index, columns=r.columns), hold))


@family
def vol_spike_reversion(d, n=5, pct=0.9, hold=5, trend=0):
    rv = d.close.pct_change().rolling(n).std()
    rank = rv.rolling(252, min_periods=126).rank(pct=True)
    entry = (rank > pct) & (d.close < _sma(d.close, 10)) & _trend_ok(d, trend)
    return _equal(hold_until(entry, d.close > _sma(d.close, 10), hold))


@family
def gap_down_reversion(d, gap=0.005, hold=3, trend=200):
    gapped = d.open < d.low.shift(1) * (1 - gap)
    entry = gapped & (d.close < d.open) & _trend_ok(d, trend)
    return _equal(hold_until(entry, d.close > d.high.shift(1), hold))


@family
def nr7_breakout(d, trend=200, max_hold=5):
    rng = d.high - d.low
    nr7 = rng <= rng.rolling(7).min()
    inside = (d.high < d.high.shift(1)) & (d.low > d.low.shift(1))
    return _equal(hold_until(nr7 & inside & _trend_ok(d, trend), d.close > d.high.shift(1), max_hold))


@family
def weekly_low_reversion(d, trend=200, max_hold=5):
    """Close below last week's low in an uptrend; exit on a close above the prior day's high."""
    # last *completed* week's low: shift weekly mins by one week
    weekly = d.low.resample("W").min()  # labelled at week end (Sunday)
    prev_low = weekly.reindex(d.low.index, method="ffill")
    entry = (d.close < prev_low) & _trend_ok(d, trend)
    return _equal(hold_until(entry, d.close > d.high.shift(1), max_hold))


@family
def turnaround_tuesday(d, trend=200):
    dow = pd.Series(d.close.index.dayofweek, index=d.close.index)
    down = d.close < d.close.shift(1)
    sig = down & _trend_ok(d, trend)
    sig = sig.mul(dow == 0, axis=0)
    return _equal(sig)


# ---------------------------------------------------------------- calendar

@family
def turn_of_month(d, before=1, after=3):
    idx = d.close.index
    dtme, day = days_to_month_end(idx), _first_day_index(idx)
    hold_next = (dtme <= before - 1) | ((day <= after - 1) & (dtme > before - 1))
    sig = pd.DataFrame({c: hold_next for c in d.close.columns})
    return _equal(sig)


@family
def mid_month_payday(d, before=2, after=2):
    """Hold around the 15th (semi-monthly payroll flows)."""
    idx = d.close.index
    nxt = next_trading_day(idx)
    near = pd.Series((nxt.day >= 15 - before * 1.5) & (nxt.day <= 15 + after * 1.5), index=idx)
    return _equal(pd.DataFrame({c: near for c in d.close.columns}))


@family
def opex_week(d):
    """Hold during the week of the monthly options expiration (3rd Friday)."""
    idx = d.close.index
    nxt = next_trading_day(idx)
    first = pd.DatetimeIndex([pd.Timestamp(t.year, t.month, 1) for t in nxt])
    tf = pd.DatetimeIndex([f + pd.Timedelta(days=(4 - f.dayofweek) % 7 + 14) for f in first])  # 3rd Friday
    in_week = pd.Series((nxt >= tf - pd.Timedelta(days=4)) & (nxt <= tf), index=idx)
    return _equal(pd.DataFrame({c: in_week for c in d.close.columns}))


@family
def day_of_week(d, days=(4,)):
    nxt = next_trading_day(d.close.index)
    on = pd.Series(np.isin(nxt.dayofweek, list(days)), index=d.close.index)
    return _equal(pd.DataFrame({c: on for c in d.close.columns}))


@family
def seasonal_switch(d, risky=("SPY",), safe=("IEF",), months=(11, 12, 1, 2, 3, 4)):
    """Hold `risky` in the given calendar months, `safe` otherwise (Halloween-style)."""
    r, s = _split(d, list(risky), list(safe))
    nxt = next_trading_day(d.close.index)
    on = pd.Series(np.isin(nxt.month, list(months)), index=d.close.index)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    for x in r:
        w[x] = on.astype(float) / len(r)
    for x in s:
        w[x] = (~on).astype(float) / len(s)
    return w


@family
def month_end_rebalance_flow(d, equity="SPY", bond="TLT", days=5, threshold=0.0):
    """Pension rebalancing: when stocks beat bonds month-to-date, rebalancers sell stocks into
    month end. Hold the month-to-date loser over the last `days` sessions."""
    c = d.close
    idx = c.index
    mtd = c / c.groupby(idx.to_period("M")).transform("first") - 1
    rel = mtd[equity] - mtd[bond]
    win = days_to_month_end(idx) <= days - 1
    w = pd.DataFrame(0.0, index=idx, columns=c.columns)
    w[bond] = (win & (rel > threshold)).astype(float)
    w[equity] = (win & (rel < -threshold)).astype(float)
    return w


@family
def fomc_cycle(d, weeks=(0, 2, 4, 6)):
    """Cieslak-Morse-Vissing-Jorgensen: equity premium is earned in even weeks of the FOMC cycle."""
    from .fomc import FOMC_DATES
    nxt = next_trading_day(d.close.index)
    pos = np.searchsorted(FOMC_DATES.values, nxt.values, side="right") - 1
    last = FOMC_DATES.values[np.clip(pos, 0, None)]
    days_since = (nxt.values - last).astype("timedelta64[D]").astype(int)
    week = (days_since + 1) // 7  # week 0 = days -1..5 around the meeting (Cieslak et al.)
    on = pd.Series(np.isin(week, list(weeks)) & (pos >= 0), index=d.close.index)
    return _equal(pd.DataFrame({c: on for c in d.close.columns}))


@family
def same_month_seasonality(d, years=5, top_k=3):
    """Heston-Sadka: assets that did well in this calendar month in past years do well again."""
    c = d.close
    m = c.resample("ME").last().pct_change()
    score = sum(m.shift(12 * y - 1) for y in range(1, years + 1)) / years  # same month last y years, for next month
    pick = _top_k(score, top_k).astype(float) / top_k
    pick = pick.where(score.notna().sum(axis=1) >= top_k, 0.0)
    w = pick.reindex(c.index, method="ffill")
    month_end = days_to_month_end(c.index) == 0
    return w.where(month_end, np.nan).ffill().fillna(0.0)


# ---------------------------------------------------------------- cross-sectional rotation

def _rotate(d, score, top_k, freq, abs_filter=None, safe=None, risky=None):
    cols = risky or list(d.close.columns)
    sc = score[cols]
    pick = _top_k(sc, top_k)
    if abs_filter is not None:
        pick &= abs_filter[cols]
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[cols] = pick.astype(float) / top_k
    if safe:
        s = [x for x in safe if x in d.close.columns]
        if s:
            spare = 1 - w.sum(axis=1)
            for x in s:
                w[x] = w[x] + spare / len(s)
    w = w.where(sc.notna().sum(axis=1) >= top_k, 0.0, axis=0)
    return _rebalance(w, freq)


@family
def xs_momentum(d, n=252, skip=21, top_k=3, freq="M", abs_filter=False, safe=None, risky=None):
    m = _ret(d.close, n, skip)
    return _rotate(d, m, top_k, freq, (m > 0) if abs_filter else None, safe, risky)


@family
def xs_riskadj_momentum(d, n=126, top_k=3, freq="M", abs_filter=True, safe=None, risky=None):
    m = _ret(d.close, n) / _vol(d.close, n)
    return _rotate(d, m, top_k, freq, (m > 0) if abs_filter else None, safe, risky)


@family
def xs_13612w(d, top_k=3, freq="M", abs_filter=True, safe=None, risky=None):
    m = _mom13612(d.close)
    return _rotate(d, m, top_k, freq, (m > 0) if abs_filter else None, safe, risky)


@family
def xs_low_vol(d, n=63, top_k=3, freq="M", trend=0, safe=None, risky=None):
    v = _vol(d.close, n)
    ok = _trend_ok(d, trend) if trend else None
    return _rotate(d, -v, top_k, freq, ok, safe, risky)


@family
def xs_reversal(d, n=5, top_k=2, freq="W", trend=0, risky=None):
    r = _ret(d.close, n)
    ok = _trend_ok(d, trend) if trend else None
    return _rotate(d, -r, top_k, freq, ok, None, risky)


@family
def xs_52w_high(d, top_k=3, freq="M", trend=0, safe=None, risky=None):
    near = d.close / d.close.rolling(252, min_periods=200).max()
    ok = _trend_ok(d, trend) if trend else None
    return _rotate(d, near, top_k, freq, ok, safe, risky)


@family
def xs_frog_in_pan(d, n=252, top_k=3, freq="M", safe=None, risky=None):
    """Da-Gurun-Warachka: momentum built from many small moves (continuous information) persists."""
    r = d.close.pct_change()
    ret = _ret(d.close, n, 21)
    pos = (r > 0).astype(float).rolling(n).mean()
    neg = (r < 0).astype(float).rolling(n).mean()
    idisc = np.sign(ret) * (neg - pos)
    score = ret.rank(axis=1, pct=True) - idisc.rank(axis=1, pct=True)
    return _rotate(d, score, top_k, freq, ret > 0, safe, risky)


@family
def xs_residual_momentum(d, n=252, market="SPY", top_k=3, freq="M", risky=None, safe=None):
    """Blitz-Huij-Martens: rank on market-residual returns, scaled by residual vol."""
    r = d.close.pct_change()
    mk = r[market] if market in r else r.mean(axis=1)
    beta = r.rolling(n).cov(mk).div(mk.rolling(n).var(), axis=0)
    res = r - beta.mul(mk, axis=0)
    score = res.rolling(n - 21).sum().shift(21) / res.rolling(n).std()
    cols = [c for c in (risky or list(r.columns)) if c != market]
    return _rotate(d, score, top_k, freq, _ret(d.close, n, 21) > 0, safe, cols)


@family
def xs_long_term_reversal(d, n=756, top_k=3, freq="M", trend=0, risky=None):
    m = _ret(d.close, n, 252)
    ok = _trend_ok(d, trend) if trend else None
    return _rotate(d, -m, top_k, freq, ok, None, risky)


@family
def xs_momentum_acceleration(d, top_k=3, freq="M", risky=None, safe=None):
    """Rank on change in momentum: 6-month return minus the prior 6-month return."""
    m = _ret(d.close, 126) - _ret(d.close, 252, 126)
    return _rotate(d, m, top_k, freq, _ret(d.close, 126) > 0, safe, risky)


@family
def xs_momentum_trend_gate(d, n=126, top_k=3, freq="M", gate="SPY", gate_n=200, safe=None, risky=None):
    """Sector/asset momentum only while the market is above its long average (crash protection)."""
    m = _ret(d.close, n)
    on = d.close[gate] > _sma(d.close[gate], gate_n)
    flt = (m > 0) & pd.DataFrame({c: on for c in d.close.columns})
    return _rotate(d, m, top_k, freq, flt, safe, risky)


@family
def xs_ma_distance(d, short=21, long=200, top_k=3, freq="M", abs_filter=True, safe=None, risky=None):
    """Avramov-Kaplanski-Subrahmanyam MAD: rank on short/long moving-average ratio (21d/200d).
    Investors anchor on the long average and under-react, so a wide gap keeps drifting."""
    mad = _sma(d.close, short) / _sma(d.close, long)
    return _rotate(d, mad, top_k, freq, (mad > 1) if abs_filter else None, safe, risky)


@family
def xs_low_max(d, n=21, top_k=3, freq="M", trend=0, safe=None, risky=None):
    """Bali-Cakici-Whitelaw MAX effect: lottery-like assets (biggest single-day jump last month)
    are overpriced and lag; hold the ones with the smallest maximum daily return."""
    mx = d.close.pct_change().rolling(n, min_periods=n).max()
    ok = _trend_ok(d, trend) if trend else None
    return _rotate(d, -mx, top_k, freq, ok, safe, risky)


@family
def generalized_momentum(d, top_k=3, n=84, wr=1.0, wv=0.5, wc=0.5, freq="M", safe=None, risky=None):
    """Keller FAA: rank on momentum (high), volatility (low) and average correlation (low)."""
    c = d.close
    cols = risky or list(c.columns)
    r = c[cols].pct_change()
    m = _ret(c[cols], n)
    v = r.rolling(n).std()
    avg_corr = pd.DataFrame(index=c.index, columns=cols, dtype=float)
    me = _period_end(c.index, freq)
    for t in c.index[me.values]:
        win = r.loc[:t].tail(n)
        if len(win) < n:
            continue
        cm = win.corr().to_numpy(copy=True)
        np.fill_diagonal(cm, np.nan)
        avg_corr.loc[t] = np.nanmean(cm, axis=1)
    avg_corr = avg_corr.ffill()
    score = -(wr * m.rank(axis=1, ascending=False) + wv * v.rank(axis=1) + wc * avg_corr.rank(axis=1))
    return _rotate(d, score.reindex(columns=c.columns), top_k, freq, (_ret(c, n) > 0), safe, cols)


@family
def protective_aa(d, risky=None, safe=("IEF",), top_k=6, protection=2, n=252):
    """Keller PAA: share in bonds rises with the number of assets in a downtrend."""
    c = d.close
    rk, sf = _split(d, risky or [x for x in c.columns if x not in safe], list(safe))
    mom = c[rk] / _sma(c[rk], n) - 1
    good = (mom > 0).sum(axis=1)
    N = len(rk)
    n1 = protection * N / 4
    bf = ((N - good) / (N - n1)).clip(0, 1)
    top = _top_k(mom.where(mom > 0), top_k)
    k_held = top.sum(axis=1).replace(0, np.nan)
    w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
    w[rk] = top.astype(float).mul((1 - bf) / k_held, axis=0).fillna(0.0)
    for x in sf:
        w[x] = (1 - w[rk].sum(axis=1)) / len(sf)
    w = w.where(mom.notna().all(axis=1), 0.0, axis=0)
    return _rebalance(w, "M")


@family
def vigilant_aa(d, risky=("SPY", "EFA", "EEM", "IEF"), safe=("LQD", "IEF", "SHY"), top_k=1, breadth=1):
    """Keller VAA: hold the best risky asset only if (almost) every risky asset has positive 13612W."""
    c = d.close
    rk, sf = _split(d, list(risky), list(safe))
    m = _mom13612(c)
    bad = (m[rk] <= 0).sum(axis=1)
    off = _top_k(m[rk], top_k).astype(float) / top_k
    defn = _top_k(m[sf], 1).astype(float)
    w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
    risk_on = bad < breadth
    w[rk] = off.mul(risk_on, axis=0)
    w[sf] = w[sf].add(defn.mul(~risk_on, axis=0), fill_value=0)
    return _rebalance(w.where(m[rk + sf].notna().all(axis=1), 0.0, axis=0), "M")


@family
def canary_aa(d, canary=("EEM", "IEF"), risky=("SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT"),
              safe=("SHY", "IEF", "LQD"), top_k=4):
    """Keller DAA/BAA: canary assets with negative 13612W move part or all of the book to safety."""
    c = d.close
    can = [x for x in canary if x in c.columns]
    # a sibling-market child can name the same ETF twice: keep one
    rk, sf = _split(d, list(dict.fromkeys(risky)), list(dict.fromkeys(safe)))
    m = _mom13612(c)
    bad = (m[can] <= 0).sum(axis=1)
    cash_frac = (bad / len(can)).clip(0, 1)
    off = _top_k(m[rk], top_k).astype(float).mul((1 - cash_frac) / top_k, axis=0)
    defn = _top_k(m[sf], 1).astype(float).mul(cash_frac, axis=0)
    w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
    w[rk] = off
    w[sf] = w[sf].add(defn, fill_value=0)
    return _rebalance(w.where(m[list(set(rk + sf + can))].notna().all(axis=1), 0.0, axis=0), "M")


@family
def risk_parity_trend(d, n=63, trend=200, freq="M"):
    """Inverse-volatility weights across assets that are above their long moving average."""
    iv = 1 / _vol(d.close, n)
    iv = iv.where(d.close > _sma(d.close, trend), 0.0)
    w = iv.div(iv.sum(axis=1).replace(0, np.nan), axis=0).fillna(0.0)
    tot_ok = iv.notna().all(axis=1)
    # scale by the share of assets in an uptrend so a broad downtrend means mostly cash
    frac = (d.close > _sma(d.close, trend)).mean(axis=1)
    return _rebalance(w.mul(frac, axis=0).where(tot_ok, 0.0, axis=0), freq)


@family
def min_variance_trend(d, n=126, trend=200, freq="M"):
    """Long-only minimum variance (shrunk covariance) among assets in an uptrend."""
    c = d.close
    r = c.pct_change()
    up = c > _sma(c, trend)
    w = pd.DataFrame(np.nan, index=c.index, columns=c.columns)
    me = _period_end(c.index, freq)
    for t in c.index[me.values]:
        win = r.loc[:t].tail(n)
        sel = [x for x in c.columns if up.at[t, x]]
        if len(win) < n or not sel:
            if len(win) >= n:
                w.loc[t] = 0.0
            continue
        cov = win[sel].cov().values
        cov = 0.5 * cov + 0.5 * np.diag(np.diag(cov))
        try:
            iw = np.linalg.solve(cov, np.ones(len(sel)))
        except np.linalg.LinAlgError:
            iw = 1 / np.diag(cov)
        iw = np.clip(iw, 0, None)
        iw = iw / iw.sum() if iw.sum() > 0 else np.ones(len(sel)) / len(sel)
        row = pd.Series(0.0, index=c.columns)
        row[sel] = iw * len(sel) / len(c.columns)
        w.loc[t] = row
    return w.ffill().fillna(0.0)


# ---------------------------------------------------------------- regime / inter-market

def _switch(d, on: pd.Series, risk_on, risk_off):
    ro, rf = _split(d, list(risk_on), list(risk_off or []))
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    on = on.fillna(False).astype(bool)
    for x in ro:
        w[x] = on.astype(float) / len(ro)
    for x in rf:
        w[x] = (~on).astype(float) / len(rf)
    return w


@family
def relative_strength_switch(d, a="SPY", b="TLT", n=63, freq="W", abs_filter=False, safe=("SHY",)):
    """Hold whichever of two assets has the higher n-day return (optionally only if positive)."""
    ra, rb = _ret(d.close[a], n), _ret(d.close[b], n)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    best_a = ra > rb
    w[a] = best_a.astype(float)
    w[b] = (~best_a & rb.notna()).astype(float)
    if abs_filter:
        neg = ra.where(best_a, rb) <= 0
        w.loc[neg, [a, b]] = 0.0
        s = [x for x in safe if x in w.columns]
        for x in s:
            w[x] = neg.astype(float) / len(s)
    return _rebalance(w.where(ra.notna() & rb.notna(), 0.0, axis=0), freq)


@family
def cross_asset_tsmom(d, equities=("SPY",), bond="IEF", cash="SHY", n=252, freq="M"):
    """Pitkajarvi-Suominen-Vaittinen (JFE 2020): hold stocks only when both the stock and bond
    trailing excess returns are positive; hold bonds only when bonds are up and stocks are down.
    Each sleeve not invested sits in cash. Equal sleeves: each equity and the bond."""
    eqs = [x for x in equities if x in d.close.columns]
    rf = _ret(d.close[cash], n) if cash in d.close.columns else 0.0
    xb = _ret(d.close[bond], n) - rf
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    sleeve = 1.0 / (len(eqs) + 1)
    eq_down_any = pd.Series(False, index=d.close.index)
    for e in eqs:
        xe = _ret(d.close[e], n) - rf
        on = (xe > 0) & (xb > 0)
        w[e] = on.astype(float) * sleeve
        eq_down_any |= (xe < 0)
        if cash in w.columns:
            w[cash] += (~on & xe.notna() & xb.notna()).astype(float) * sleeve
    # bond sleeve: bond up and (any / the) equity market down
    bon = (xb > 0) & eq_down_any
    w[bond] = w[bond] + bon.astype(float) * sleeve
    if cash in w.columns:
        w[cash] += (~bon & xb.notna()).astype(float) * sleeve
    w = w.where(xb.notna(), 0.0, axis=0)
    return _rebalance(w, freq)


@family
def ratio_regime(d, num="HYG", den="IEF", n=50, risk_on=("SPY",), risk_off=("IEF",)):
    """Risk-on when the num/den price ratio is above its moving average (credit, cyclicals, etc.)."""
    ratio = d.close[num] / d.close[den]
    return _switch(d, ratio > _sma(ratio, n), risk_on, risk_off)


@family
def lead_lag(d, leader="XLF", n=20, risk_on=("SPY",), risk_off=("SHY",), invert=False):
    """Hold the target when the leading asset's recent return is positive (negative if invert)."""
    r = _ret(d.close[leader], n)
    on = (r < 0) if invert else (r > 0)
    return _switch(d, on & r.notna(), risk_on, risk_off)


@family
def vol_regime(d, n=20, long_n=252, risk_on=("SPY",), risk_off=("IEF",), on="SPY"):
    rv = _vol(d.close[on], n)
    med = rv.rolling(long_n, min_periods=126).median()
    return _switch(d, (rv < med) & med.notna(), risk_on, risk_off)


@family
def vix_term_structure(d, n=5, threshold=1.0, risk_on=("SPY",), risk_off=("IEF",), near="^VIX", far="^VIX3M"):
    """Risk-on while the VIX curve is in contango: the n-day average of VIX / VIX3M is below `threshold`.
    Backwardation (near-term fear above 3-month fear) marks the stress phases where stocks fall hardest."""
    if near not in d.close.columns or far not in d.close.columns:
        return _switch(d, pd.Series(False, index=d.close.index), risk_on, risk_off)
    ratio = (d.close[near] / d.close[far]).rolling(n, min_periods=1).mean()
    return _switch(d, (ratio < threshold) & ratio.notna(), risk_on, risk_off)


@family
def sma_switch(d, on="SPY", n=200, risk_on=("SSO",), risk_off=("SHY",)):
    """Gayed & Bilello's leverage rotation: hold the (leveraged) risk-on ETF while `on` closes above its
    n-day average, otherwise the safe ETF."""
    c = d.close[on]
    return _switch(d, (c > _sma(c, n)) & _sma(c, n).notna(), risk_on, risk_off)


@family
def trend_and_vol(d, trend=200, n=20, long_n=252, risk_on=("SPY",), risk_off=("IEF",), on="SPY"):
    c = d.close[on]
    rv = _vol(d.close[on], n)
    med = rv.rolling(long_n, min_periods=min(126, int(long_n))).median()
    return _switch(d, (c > _sma(c, trend)) & ((rv < med) | (c > c.rolling(20).max().shift(1) * 0.98)),
                   risk_on, risk_off)


@family
def breadth_regime(d, members=None, n=200, threshold=0.5, risk_on=("SPY",), risk_off=("IEF",)):
    """Risk-on when more than `threshold` of the members trade above their n-day average."""
    mem = [x for x in (members or d.close.columns) if x in d.close.columns]
    above = (d.close[mem] > _sma(d.close[mem], n)).mean(axis=1)
    return _switch(d, (above > threshold) & d.close[mem].notna().all(axis=1), risk_on, risk_off)


@family
def breadth_scaled(d, members=None, n=200, target="SPY", safe="IEF"):
    """Equity weight = share of members above their moving average, rest in bonds."""
    mem = [x for x in (members or d.close.columns) if x in d.close.columns]
    frac = (d.close[mem] > _sma(d.close[mem], n)).mean(axis=1)
    frac = (frac * 4).round() / 4  # quarter steps keep turnover down
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[target] = frac
    w[safe] = 1 - frac
    return w.where(_sma(d.close[mem], n).notna().all(axis=1), 0.0, axis=0)


@family
def stock_bond_corr_regime(d, eq="SPY", bond="TLT", n=63, trend=200):
    """Balanced stock/bond when their correlation is negative (bonds hedge); otherwise only what trends."""
    r = d.close[[eq, bond]].pct_change()
    corr = r[eq].rolling(n).corr(r[bond])
    up_e = d.close[eq] > _sma(d.close[eq], trend)
    up_b = d.close[bond] > _sma(d.close[bond], trend)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    hedge = corr < 0
    w[eq] = np.where(hedge, 0.6, up_e * 0.5)
    w[bond] = np.where(hedge, 0.4, up_b * 0.5)
    return _rebalance(w.where(corr.notna(), 0.0, axis=0), "W")


@family
def pairs_reversion(d, a="XLY", b="XLP", n=20, entry=2.0, long_only=False, max_hold=20):
    """Log price-ratio z-score: buy the cheap leg (and short the rich one) until it reverts."""
    lr = np.log(d.close[a] / d.close[b])
    z = (lr - lr.rolling(n).mean()) / lr.rolling(n).std()
    idx = d.close.index
    cheap_a = hold_until((z < -entry).to_frame("x"), (z > 0).to_frame("x"), max_hold)["x"]
    cheap_b = hold_until((z > entry).to_frame("x"), (z < 0).to_frame("x"), max_hold)["x"]
    w = pd.DataFrame(0.0, index=idx, columns=d.close.columns)
    if long_only:
        w[a], w[b] = cheap_a, cheap_b
    else:
        w[a] = 0.5 * (cheap_a - cheap_b)
        w[b] = 0.5 * (cheap_b - cheap_a)
    return w


# ---------------------------------------------------------------- overlays

def overlay_vol_target(w: pd.DataFrame, d: MarketData, target=0.10, n=20) -> pd.DataFrame:
    """Scale each position by target / its realized vol (never above the original size)."""
    rv = _vol(d.close[w.columns], n)
    return w * (target / rv).clip(upper=1.0).fillna(0.0)


def overlay_market_trend(w: pd.DataFrame, d: MarketData, on="SPY", n=200) -> pd.DataFrame:
    """Drop long risk positions while the market is below its n-day average (bonds/gold/cash stay)."""
    if on not in d.close.columns:
        return w
    up = d.close[on] > _sma(d.close[on], n)
    defensive = [c for c in w.columns if c in {"TLT", "IEF", "SHY", "AGG", "BND", "GLD", "TIP", "LQD"}]
    risk = [c for c in w.columns if c not in defensive]
    out = w.copy()
    out[risk] = out[risk].mul(up.astype(float), axis=0)
    return out


def overlay_crash_vol(w: pd.DataFrame, d: MarketData, on="SPY", pct=0.8, scale=0.5) -> pd.DataFrame:
    """Halve exposure when the market's 20-day vol is in the top 20% of its past year."""
    if on not in d.close.columns:
        return w
    rv = _vol(d.close[on], 20)
    hot = rv.rolling(252, min_periods=126).rank(pct=True) > pct
    return w.mul(np.where(hot, scale, 1.0), axis=0)


OVERLAYS = {"vol_target": overlay_vol_target, "market_trend": overlay_market_trend,
            "crash_vol": overlay_crash_vol}


def compute(data: MarketData, family: str, symbols: list, params: dict, overlays: list,
            trade_symbols: list | None = None) -> pd.DataFrame:
    """Weights for one rule (or a blend of rules) on `data`."""
    need = list(dict.fromkeys(symbols))
    d = data.subset(need) if need else data
    if family == "blend":
        w = _blend(data, **params)
    else:
        p = {k: (tuple(v) if isinstance(v, list) and k in ("lookbacks", "days", "months", "weeks") else v)
             for k, v in params.items()}
        w = FAMILIES[family](d, **p)
        w = w.reindex(columns=d.close.columns).fillna(0.0)
    for ov in overlays:
        name, kw = (ov, {}) if isinstance(ov, str) else (ov[0], ov[1])
        w = OVERLAYS[name](w, data.subset(list(set(need) | {"SPY"})), **kw).reindex(columns=w.columns)
    tradeable = [s for s in (trade_symbols or w.columns) if s in w.columns]
    return w[tradeable].fillna(0.0)


def _blend(data: MarketData, parts: list, risk_parity: bool = False) -> pd.DataFrame:
    """Run several rules side by side, each on an equal (or equal-risk) share of the book.
    Combining unrelated edges is the classic way to lift a portfolio's Sharpe above its parts'."""
    ws = [compute(data, x["family"], x["symbols"], x.get("params") or {}, x.get("overlays") or [],
                  x.get("trade_symbols")) for x in parts]
    cols = list(dict.fromkeys(c for w in ws for c in w.columns))
    idx = data.close.index
    ws = [w.reindex(index=idx, columns=cols).fillna(0.0) for w in ws]
    if risk_parity:
        # size each part by the inverse of its own trailing 63-day volatility (past data only)
        rets = data.close[cols].pct_change().fillna(0.0)
        vols = [((w.shift(1) * rets).sum(axis=1)).rolling(63, min_periods=21).std() for w in ws]
        inv = [1 / v.replace(0, np.nan) for v in vols]
        tot = sum(x.fillna(0) for x in inv).replace(0, np.nan)
        shares = [(x / tot).fillna(1 / len(ws)) for x in inv]
    else:
        shares = [pd.Series(1 / len(ws), index=idx)] * len(ws)
    return sum(w.mul(sh, axis=0) for w, sh in zip(ws, shares))


class BacklogStrategy(Strategy):
    """A backlog idea: one family + params + overlays. Subclassed by generated candidate files."""

    family: str = ""
    backlog_id: int = 0
    overlays: list = []          # [name] or [[name, {params}]]
    trade_symbols: list = []     # signal-only symbols (e.g. a leader ETF) are left out of this

    def weights(self, data: MarketData) -> pd.DataFrame:
        return compute(data, self.family, self.symbols, self.params, self.overlays, self.trade_symbols)


# price-action / smart-money / indicator rules for Jaylen's 50 categories (registers more families)
from . import price_action  # noqa: E402,F401
# one brand-new category per 2-hour research sprint (autotrader/sprint.py)
from . import sprint_families  # noqa: E402,F401
