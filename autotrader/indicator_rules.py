"""Indicator and moving-average rules for categories 81-150 of Jaylen's list (2026-12-09).

Two generic families cover most classic indicators with the textbook trading modes, so each indicator is
tested the way its author (or the standard texts: Murphy, Kaufman, Colby's Encyclopedia of Technical Market
Indicators) describes it:

- osc_rule(ind, mode): ind = rsi, cci, stoch (fast), slow_stoch, dss (double smoothed stochastic), williams,
  mfi, roc, mom, tsi, cmf, trix, aroon, force, eom, macd_hist, ppo, obv, ad, vol_osc, di.
  mode "level"  : buy oversold (below lo), exit at the midline       (mean reversion)
       "zero"   : long while above the midline/zero line             (centerline / trend)
       "signal" : long while above its own signal line (EMA)          (crossovers, histogram turns)
       "divergence" / "hidden_divergence": regular or hidden divergence at confirmed swing lows
- ma_rule(kind, mode): kind = sma, ema, wma, hma, dema, tema, zlema, kama.
  mode trend, cross, triple, ribbon, envelope (revert/break), pullback, bounce, reversal, slope, mtf.

Plus single rules whose logic is unique: Wilder's RSI failure swing, RSI range shift, Elder ray, Parabolic
SAR, Bollinger walking / width / re-entry, Keltner mean reversion, ATR breakout and ATR (volatility) stop.
Every rule uses data up to bar t only; weights are split equally across symbols.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .families import OVERLAYS, _atr, _sma, _trend_ok
from .indicators import rsi
from .price_action import NAN, _assemble, _reset_arr, _sim, _warmup, pa, swings
from .strategy import MarketData


# ---------------------------------------------------------------- moving averages
def wma(x: pd.DataFrame, n: int) -> pd.DataFrame:
    w = np.arange(1, n + 1, dtype=float)
    out = np.full(x.shape, NAN)
    v = x.values.astype(float)
    if len(v) >= n:
        from numpy.lib.stride_tricks import sliding_window_view
        win = sliding_window_view(v, n, axis=0)            # (N-n+1, cols, n)
        out[n - 1:] = (win * w).sum(axis=2) / w.sum()
    return pd.DataFrame(out, index=x.index, columns=x.columns)


def ema(x, n):
    return x.ewm(span=max(1, int(n)), adjust=False, min_periods=max(1, int(n))).mean()


def hma(x, n):
    n = max(2, int(n))
    return wma(2 * wma(x, max(1, n // 2)) - wma(x, n), max(1, int(np.sqrt(n))))


def kama(x: pd.DataFrame, n=10, fast=2, slow=30) -> pd.DataFrame:
    """Kaufman adaptive moving average (efficiency ratio sets the smoothing)."""
    change = (x - x.shift(n)).abs()
    vol = x.diff().abs().rolling(n).sum()
    er = (change / vol.replace(0, np.nan)).fillna(0)
    sc = (er * (2 / (fast + 1) - 2 / (slow + 1)) + 2 / (slow + 1)) ** 2
    out = np.full(x.shape, NAN)
    v, s = x.values, sc.values
    for j in range(x.shape[1]):
        prev = NAN
        for i in range(len(v)):
            if i < n or np.isnan(v[i, j]):
                continue
            prev = v[i, j] if np.isnan(prev) else prev + s[i, j] * (v[i, j] - prev)
            out[i, j] = prev
    return pd.DataFrame(out, index=x.index, columns=x.columns)


def ma(x, n, kind="ema"):
    n = max(1, int(n))
    if kind == "sma":
        return _sma(x, n)
    if kind == "ema":
        return ema(x, n)
    if kind == "wma":
        return wma(x, n)
    if kind == "hma":
        return hma(x, n)
    if kind == "dema":
        e = ema(x, n)
        return 2 * e - ema(e, n)
    if kind == "tema":
        e1 = ema(x, n)
        e2 = ema(e1, n)
        return 3 * e1 - 3 * e2 + ema(e2, n)
    if kind == "zlema":
        lag = (n - 1) // 2
        return ema(x + (x - x.shift(lag)), n)
    if kind == "kama":
        return kama(x, n)
    raise ValueError(kind)


@pa
def ma_rule(d, kind="ema", mode="trend", n=50, fast=20, slow=50, mid=0, pct=0.03, tol=0.005, k=5, slope_thr=0.0,
            max_hold=20, side="long", short=False, reset=None):
    """Moving-average rules (categories 101-120: triple, Hull, weighted, adaptive/KAMA, ribbon, envelope,
    pullback, bounce, reversal, golden/death cross, 9/20/50/100/200 averages, multi-timeframe, slope).
    trend: price above MA(n). cross: MA(fast) > MA(slow) (golden cross; side="short" = death cross).
    triple: fast > mid > slow, exit when fast < mid. ribbon: six averages from fast to slow all in order.
    envelope: buy a close pct below MA(n), exit at the MA (pct < 0 = breakout above MA*(1+|pct|)).
    pullback: in an uptrend (above MA(slow)) buy a close back above MA(fast) after a dip below it.
    bounce: low touches MA(n) within tol and closes above, with MA(n) rising. reversal: first close above MA(n)
    after k closes below it. slope: MA(n) rising more than slope_thr per bar (fraction of price).
    mtf: higher-timeframe trend (close > MA(slow), roughly a weekly average) AND MA(fast) > MA(n).
    short=True (used by the generic intraday/evolution variants) = side "both"."""
    if short and side == "long":
        side = "both"
    c = d.close
    m = lambda p: ma(c, p, kind)  # noqa: E731
    N = len(c)
    z = np.full(N, NAN)
    exit_l = exit_s = None
    stop_l = stop_s = None
    if mode == "trend":
        el, es = c > m(n), c < m(n)
        hold = True
    elif mode == "cross":
        el, es = m(fast) > m(slow), m(fast) < m(slow)
        hold = True
    elif mode == "triple":
        mm = mid or (fast + slow) // 2
        f, md, s = m(fast), m(mm), m(slow)
        el, es = (f > md) & (md > s), (f < md) & (md < s)
        exit_l, exit_s = f < md, f > md
        hold = False
    elif mode == "ribbon":
        lens = np.linspace(fast, slow, 6).round().astype(int)
        ms = [m(p) for p in lens]
        up = np.logical_and.reduce([(ms[i] > ms[i + 1]).values for i in range(5)])
        dn = np.logical_and.reduce([(ms[i] < ms[i + 1]).values for i in range(5)])
        el = pd.DataFrame(up, index=c.index, columns=c.columns)
        es = pd.DataFrame(dn, index=c.index, columns=c.columns)
        exit_l, exit_s = c < ms[-1], c > ms[-1]
        hold = False
    elif mode == "envelope":
        mn = m(n)
        if pct >= 0:
            el, es = c < mn * (1 - pct), c > mn * (1 + pct)
            exit_l, exit_s = c > mn, c < mn
        else:
            el, es = c > mn * (1 + abs(pct)), c < mn * (1 - abs(pct))
            exit_l, exit_s = c < mn, c > mn
        hold = False
    elif mode == "pullback":
        f, s = m(fast), m(slow)
        el = (c > s) & (c > f) & (c.shift(1) <= f.shift(1))
        es = (c < s) & (c < f) & (c.shift(1) >= f.shift(1))
        exit_l, exit_s = c < s, c > s
        hold = False
    elif mode == "bounce":
        mn = m(n)
        el = (d.low <= mn * (1 + tol)) & (c > mn) & (mn > mn.shift(5))
        es = (d.high >= mn * (1 - tol)) & (c < mn) & (mn < mn.shift(5))
        stop_l, stop_s = mn * (1 - 2 * tol), mn * (1 + 2 * tol)
        hold = False
    elif mode == "reversal":
        mn = m(n)
        below = (c < mn).astype(int).rolling(int(k)).sum().shift(1) == int(k)
        above = (c > mn).astype(int).rolling(int(k)).sum().shift(1) == int(k)
        el, es = below & (c > mn), above & (c < mn)
        exit_l, exit_s = c < mn, c > mn
        hold = False
    elif mode == "slope":
        mn = m(n)
        sl = (mn - mn.shift(int(k))) / (int(k) * c)
        el, es = sl > slope_thr, sl < -slope_thr
        hold = True
    elif mode == "mtf":
        hi_tf = m(slow)
        el = (c > hi_tf) & (m(fast) > m(n))
        es = (c < hi_tf) & (m(fast) < m(n))
        hold = True
    else:
        raise ValueError(mode)
    warm = max(n, slow, fast) * (3 if kind in ("dema", "tema") else 1)
    if hold:
        w = el.astype(float) * (side in ("long", "both")) - es.astype(float) * (side in ("short", "both"))
        return _warmup(w.fillna(0.0), warm) / max(w.shape[1], 1)

    def one(s):
        sl_ = stop_l[s].values if stop_l is not None else z
        ss_ = stop_s[s].values if stop_s is not None else z
        pos = _sim(c[s].values, el[s].fillna(False).values if side in ("long", "both") else np.zeros(N, bool),
                   sl_, z, es[s].fillna(False).values if side in ("short", "both") else None, ss_, z, int(max_hold),
                   exit_l=None if exit_l is None else exit_l[s].fillna(False).values,
                   exit_s=None if exit_s is None else exit_s[s].fillna(False).values, reset=_reset_arr(reset, N))
        pos[:warm] = 0
        return pos
    return _assemble(d, one)


# ---------------------------------------------------------------- oscillators
def _stoch_k(d, n=14):
    hh, ll = d.high.rolling(n).max(), d.low.rolling(n).min()
    return 100 * (d.close - ll) / (hh - ll).replace(0, np.nan)


def _cci(d, n=20):
    tp = (d.high + d.low + d.close) / 3
    m = tp.rolling(n).mean()
    v = tp.values.astype(float)
    mad = np.full(v.shape, NAN)
    if len(v) >= n:
        from numpy.lib.stride_tricks import sliding_window_view
        win = sliding_window_view(v, n, axis=0)
        mad[n - 1:] = np.abs(win - win.mean(axis=2, keepdims=True)).mean(axis=2)
    return (tp - m) / (0.015 * pd.DataFrame(mad, index=tp.index, columns=tp.columns)).replace(0, np.nan)


def _mfv(d):
    rng = (d.high - d.low).replace(0, np.nan)
    return (((d.close - d.low) - (d.high - d.close)) / rng).fillna(0) * d.volume


def oscillator(d: MarketData, ind: str, n: int | None = None) -> tuple[pd.DataFrame, float, float, float]:
    """Indicator series plus its textbook (lo, mid, hi) levels."""
    c = d.close
    if ind == "rsi":
        return rsi(c, n or 14), 30, 50, 70
    if ind == "cci":
        return _cci(d, n or 20), -100, 0, 100
    if ind == "stoch":
        return _stoch_k(d, n or 14), 20, 50, 80
    if ind == "slow_stoch":
        return _stoch_k(d, n or 14).rolling(3).mean(), 20, 50, 80
    if ind == "dss":                                   # Bressert double smoothed stochastic
        n = n or 13
        s1 = ema(_stoch_k(d, n), 3)
        hh, ll = s1.rolling(n).max(), s1.rolling(n).min()
        return ema(100 * (s1 - ll) / (hh - ll).replace(0, np.nan), 3), 20, 50, 80
    if ind == "williams":
        n = n or 14
        hh, ll = d.high.rolling(n).max(), d.low.rolling(n).min()
        return -100 * (hh - c) / (hh - ll).replace(0, np.nan), -80, -50, -20
    if ind == "mfi":
        n = n or 14
        tp = (d.high + d.low + c) / 3
        mf = tp * d.volume
        pos = mf.where(tp > tp.shift(1), 0).rolling(n).sum()
        neg = mf.where(tp < tp.shift(1), 0).rolling(n).sum()
        return 100 - 100 / (1 + pos / neg.replace(0, np.nan)), 20, 50, 80
    if ind == "roc":
        return 100 * (c / c.shift(n or 12) - 1), -5, 0, 5
    if ind == "mom":
        n = n or 10
        return (c - c.shift(n)) / c.shift(n) * 100, -5, 0, 5
    if ind == "tsi":
        m = c.diff()
        n = n or 25
        return 100 * ema(ema(m, n), 13) / ema(ema(m.abs(), n), 13).replace(0, np.nan), -25, 0, 25
    if ind == "cmf":
        n = n or 20
        return _mfv(d).rolling(n).sum() / d.volume.rolling(n).sum().replace(0, np.nan), -0.05, 0, 0.05
    if ind == "trix":
        n = n or 15
        return 100 * ema(ema(ema(c, n), n), n).pct_change(), -0.1, 0, 0.1
    if ind == "aroon":
        n = n or 25
        up = 100 * d.high.rolling(n + 1).apply(np.argmax, raw=True) / n
        dn = 100 * d.low.rolling(n + 1).apply(np.argmin, raw=True) / n
        return up - dn, -50, 0, 50
    if ind == "force":
        n = n or 13
        f = ema(c.diff() * d.volume, n)
        return f / (d.volume.rolling(50, min_periods=20).mean() * c), -0.002, 0, 0.002   # scale-free
    if ind == "eom":
        n = n or 14
        mid_ = (d.high + d.low) / 2
        box = (d.volume / d.volume.rolling(50, min_periods=20).mean()) / ((d.high - d.low) / c).replace(0, np.nan)
        return ((mid_ - mid_.shift(1)) / c / box.replace(0, np.nan)).rolling(n).mean(), -1e-4, 0, 1e-4
    if ind == "macd_hist":
        m = ema(c, 12) - ema(c, 26)
        return (m - ema(m, 9)) / c * 100, -0.5, 0, 0.5
    if ind == "macd":
        return (ema(c, 12) - ema(c, 26)) / c * 100, -1, 0, 1
    if ind == "ppo":
        return 100 * (ema(c, 12) - ema(c, 26)) / ema(c, 26), -1, 0, 1
    if ind == "obv":
        obv = (np.sign(c.diff()).fillna(0) * d.volume).cumsum()
        return obv - ema(obv, n or 20), NAN, 0, NAN
    if ind == "ad":
        ad = _mfv(d).cumsum()
        return ad - ema(ad, n or 20), NAN, 0, NAN
    if ind == "vol_osc":
        v = d.volume
        vo = (ema(v, 5) - ema(v, n or 20)) / ema(v, n or 20)
        return vo * np.sign(c - ema(c, 20)), NAN, 0, NAN   # volume expansion in the direction of the trend
    if ind == "di":
        from .price_action import _adx
        _, pdi, ndi = _adx(d, n or 14)
        return pdi - ndi, NAN, 0, NAN
    raise ValueError(ind)


@pa
def osc_rule(d, ind="rsi", mode="level", n=0, lo=None, hi=None, sig=9, k=3, lookback=40, trend=0, max_hold=20,
             short=False, reset=None):
    """Generic oscillator rule (see module doc). n=0 uses the indicator's standard length; lo/hi default to its
    textbook oversold/overbought levels."""
    o, L, M, H = oscillator(d, ind, int(n) or None)
    L = L if lo is None else lo
    H = H if hi is None else hi
    c = d.close
    N = len(c)
    z = np.full(N, NAN)
    tr = _trend_ok(d, trend)
    if mode == "zero":
        w = ((o > M) & tr).astype(float) - ((o < M).astype(float) if short else 0.0)
        return _warmup(w.fillna(0.0), 60) / max(w.shape[1], 1)
    if mode == "signal":
        s = o.ewm(span=int(sig), adjust=False).mean()
        w = ((o > s) & tr).astype(float) - ((o < s).astype(float) if short else 0.0)
        return _warmup(w.fillna(0.0), 60) / max(w.shape[1], 1)
    if mode == "level":
        if np.isnan(L):
            raise ValueError(f"{ind} has no oversold level")
        el, es = (o < L) & tr, (o > H)
        xl, xs = o > M, o < M
    elif mode in ("divergence", "hidden_divergence"):
        sw = swings(d, k)
        hidden = mode == "hidden_divergence"
        el = pd.DataFrame(False, index=c.index, columns=c.columns)
        es = el.copy()
        for s_ in c.columns:
            ov = o[s_].values
            l1, l2, i1, i2 = (sw[x][s_].values for x in ("l1", "l2", "l1i", "l2i"))
            h1, h2, j1, j2 = (sw[x][s_].values for x in ("h1", "h2", "h1i", "h2i"))
            a1, a2 = np.zeros(N, bool), np.zeros(N, bool)
            for t in range(1, N):
                if not np.isnan(i1[t]) and i1[t] != i1[t - 1] and not np.isnan(i2[t]) and i1[t] - i2[t] <= lookback:
                    a, b = int(i1[t]), int(i2[t])
                    if not hidden and l1[t] < l2[t] and ov[a] > ov[b]:
                        a1[t] = True
                    if hidden and l1[t] > l2[t] and ov[a] < ov[b]:
                        a1[t] = True
                if not np.isnan(j1[t]) and j1[t] != j1[t - 1] and not np.isnan(j2[t]) and j1[t] - j2[t] <= lookback:
                    a, b = int(j1[t]), int(j2[t])
                    if not hidden and h1[t] > h2[t] and ov[a] < ov[b]:
                        a2[t] = True
                    if hidden and h1[t] < h2[t] and ov[a] > ov[b]:
                        a2[t] = True
            el[s_], es[s_] = a1, a2
        el &= tr
        xl, xs = (o > H) if not np.isnan(H) else (o < M), (o < L) if not np.isnan(L) else (o > M)
    else:
        raise ValueError(mode)

    def one(s_):
        pos = _sim(c[s_].values, el[s_].fillna(False).values, z, z, es[s_].fillna(False).values if short else None,
                   z, z, int(max_hold), exit_l=xl[s_].fillna(False).values, exit_s=xs[s_].fillna(False).values,
                   reset=_reset_arr(reset, N))
        pos[:60] = 0
        return pos
    return _assemble(d, one)


# ---------------------------------------------------------------- unique indicator rules
@pa
def rsi_failure_swing(d, n=14, lo=30, hi=70, max_hold=20, short=False, reset=None):
    """Wilder's failure swing (1978): RSI falls below 30, bounces to a peak X, dips again but holds above 30,
    then closes above X: buy. Exit when RSI > 70 or after max_hold. Top failure swing mirrors it."""
    r = rsi(d.close, int(n))
    N = len(r)
    z = np.full(N, NAN)

    def one(s):
        v = r[s].values
        el, es = np.zeros(N, bool), np.zeros(N, bool)
        st, X = 0, NAN              # bottom: 0 idle, 1 below lo, 2 bounced (peak X tracked), 3 held above lo
        st2, Y = 0, NAN
        for i in range(1, N):
            x = v[i]
            if st == 0 and x < lo:
                st = 1
            elif st == 1 and x > lo:
                st, X = 2, x
            elif st == 2:
                if x > X and v[i - 1] >= X:
                    X = x
                elif x < v[i - 1]:
                    st = 3 if x > lo else 1
            elif st == 3:
                if x <= lo:
                    st = 1
                elif x > X:
                    el[i], st = True, 0
            if st2 == 0 and x > hi:
                st2 = 1
            elif st2 == 1 and x < hi:
                st2, Y = 2, x
            elif st2 == 2:
                if x < Y and v[i - 1] <= Y:
                    Y = x
                elif x > v[i - 1]:
                    st2 = 3 if x < hi else 1
            elif st2 == 3:
                if x >= hi:
                    st2 = 1
                elif x < Y:
                    es[i], st2 = True, 0
        return _sim(d.close[s].values, el, z, z, es if short else None, z, z, int(max_hold),
                    exit_l=v > hi, exit_s=v < lo, reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def rsi_range_shift(d, n=14, window=40, short=False, reset=None):
    """Cardwell/Brown RSI range shift: in bull markets RSI holds 40-80, in bear markets 20-60. Long while RSI
    has not closed below 40 in the last `window` bars and reached 70 at least once; short mirrors it."""
    r = rsi(d.close, int(n))
    bull = (r.rolling(window).min() >= 40) & (r.rolling(window).max() >= 70)
    bear = (r.rolling(window).max() <= 60) & (r.rolling(window).min() <= 30)
    w = bull.astype(float) - (bear.astype(float) if short else 0.0)
    return _warmup(w.fillna(0.0), window + n) / max(w.shape[1], 1)


@pa
def elder_ray(d, n=13, max_hold=20, short=False, reset=None):
    """Elder ray (Elder, 'Trading for a Living' 1993): with the 13-bar EMA rising, buy when bear power
    (low - EMA) is negative but rising; exit when bull power (high - EMA) makes a lower high or the EMA turns
    down. Shorts mirror it."""
    e = ema(d.close, int(n))
    bull, bear = d.high - e, d.low - e
    up = e > e.shift(1)
    el = up & (bear < 0) & (bear > bear.shift(1))
    es = ~up & (bull > 0) & (bull < bull.shift(1))
    xl = ~up | ((bull < bull.shift(1)) & (bull.shift(1) < bull.shift(2)))
    xs = up | ((bear > bear.shift(1)) & (bear.shift(1) > bear.shift(2)))
    N = len(e)
    z = np.full(N, NAN)

    def one(s):
        return _sim(d.close[s].values, el[s].fillna(False).values, z, z, es[s].fillna(False).values if short else None,
                    z, z, int(max_hold), exit_l=xl[s].fillna(False).values, exit_s=xs[s].fillna(False).values,
                    reset=_reset_arr(reset, N))
    return _assemble(d, one)


def _psar(h, l, af0=0.02, step=0.02, amax=0.2):
    n = len(h)
    out = np.full(n, NAN)
    dr = np.zeros(n)
    if n < 3:
        return out, dr
    up, sar, ep, af = True, l[0], h[0], af0
    for i in range(1, n):
        if np.isnan(h[i]) or np.isnan(l[i]):
            continue
        sar = sar + af * (ep - sar)
        if up:
            sar = min(sar, l[i - 1], l[i - 2] if i > 1 else l[i - 1])
            if l[i] < sar:
                up, sar, ep, af = False, ep, l[i], af0
            elif h[i] > ep:
                ep, af = h[i], min(af + step, amax)
        else:
            sar = max(sar, h[i - 1], h[i - 2] if i > 1 else h[i - 1])
            if h[i] > sar:
                up, sar, ep, af = True, ep, h[i], af0
            elif l[i] < ep:
                ep, af = l[i], min(af + step, amax)
        out[i], dr[i] = sar, 1 if up else -1
    return out, dr


@pa
def parabolic_sar(d, af=0.02, amax=0.2, short=False, reset=None):
    """Wilder's Parabolic SAR (stop and reverse): long while the SAR is below price, short (or flat) above."""
    out = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    for s in d.close.columns:
        _, dr = _psar(d.high[s].values, d.low[s].values, af, af, amax)
        out[s] = np.where(dr > 0, 1.0, -1.0 if short else 0.0)
    return _warmup(out, 5) / max(out.shape[1], 1)


@pa
def bollinger_rule(d, mode="walk", n=20, k=2.0, pct=0.2, window=126, max_hold=20, short=False, reset=None):
    """More Bollinger Band rules (Bollinger 2001). walk: band walking - after a close above the upper band, stay
    long while closes hold above the middle band. width: long when band width expands from its lowest `pct`
    of the past `window` bars with price above the middle band. reentry: after a close below the lower band,
    buy the first close back inside it; exit at the middle band (shorts mirror)."""
    m, sd = _sma(d.close, int(n)), d.close.rolling(int(n)).std()
    up, lo = m + k * sd, m - k * sd
    c = d.close
    N = len(c)
    zz = np.full(N, NAN)
    if mode == "walk":
        el, es = c > up, c < lo
        xl, xs = c < m, c > m
    elif mode == "width":
        width = (up - lo) / m
        rank = width.rolling(int(window), min_periods=max(20, int(window) // 2)).rank(pct=True)
        exp = (rank.shift(5) <= pct) & (width > width.shift(5) * 1.2)
        el, es = exp & (c > m), exp & (c < m)
        xl, xs = c < m, c > m
    else:
        el = (c.shift(1) < lo.shift(1)) & (c > lo)
        es = (c.shift(1) > up.shift(1)) & (c < up)
        xl, xs = c > m, c < m

    def one(s):
        return _sim(c[s].values, el[s].fillna(False).values, zz, zz, es[s].fillna(False).values if short else None,
                    zz, zz, int(max_hold), exit_l=xl[s].fillna(False).values, exit_s=xs[s].fillna(False).values,
                    reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def keltner_reversion(d, n=20, k=2.0, max_hold=10, trend=0, short=False, reset=None):
    """Keltner channel mean reversion: buy a close below EMA(n) - k ATR, exit back at the EMA."""
    e = ema(d.close, int(n))
    a = _atr(d, int(n))
    el = (d.close < e - k * a) & _trend_ok(d, trend)
    es = d.close > e + k * a
    N = len(e)
    z = np.full(N, NAN)

    def one(s):
        return _sim(d.close[s].values, el[s].fillna(False).values, z, e[s].values,
                    es[s].fillna(False).values if short else None, z, e[s].values, int(max_hold),
                    reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def atr_rule(d, mode="breakout", n=14, k=2.0, short=False, reset=None):
    """ATR rules. breakout: close more than k ATR above the previous close starts a long, held with a k ATR
    trailing stop (shorts mirror). stop: volatility-stop trend system (Wilder) - long until the close falls k
    ATR below the highest close since entry, then wait for a close k ATR above the lowest close to go long again."""
    a = _atr(d, int(n)).shift(1)
    c = d.close
    N = len(c)
    z = np.full(N, NAN)
    if mode == "breakout":
        el, es = c > c.shift(1) + k * a, c < c.shift(1) - k * a
    else:
        lo_run = c.rolling(int(n)).min()
        hi_run = c.rolling(int(n)).max()
        el, es = c > lo_run + k * a, c < hi_run - k * a

    def one(s):
        return _sim(c[s].values, el[s].fillna(False).values, z, z, es[s].fillna(False).values if short else None,
                    z, z, 0, trail=(k * a)[s].values, reset=_reset_arr(reset, N))
    return _assemble(d, one)


# ---------------------------------------------------------------- overlays (position sizing and exits, 463-489)
def _entry_state(w: pd.Series):
    """Bars since entry and entry index for a weight series (entry = change from 0 to non-zero or sign flip)."""
    v = w.values
    age = np.zeros(len(v), int)
    ent = np.full(len(v), -1)
    for i in range(len(v)):
        if v[i] != 0 and (i == 0 or np.sign(v[i - 1]) != np.sign(v[i])):
            age[i], ent[i] = 0, i
        elif v[i] != 0:
            age[i], ent[i] = age[i - 1] + 1, ent[i - 1]
    return age, ent


def overlay_chandelier(w, d, n=22, mult=3.0):
    """Chandelier exit (LeBeau): close a long when the close falls mult ATR below the highest close since
    entry; stay out until the rule itself goes flat, then follow it again."""
    a = _atr(d, n).reindex(columns=w.columns)
    c = d.close.reindex(columns=w.columns)
    out = w.copy()
    for s in w.columns:
        v, cc, aa = w[s].values, c[s].values, a[s].values
        res = v.copy()
        best, blocked = NAN, False
        for i in range(len(v)):
            if v[i] == 0 or (i and np.sign(v[i]) != np.sign(v[i - 1])):
                blocked, best = False, cc[i] if v[i] != 0 else NAN
            if v[i] == 0:
                continue
            best = (max(best, cc[i]) if v[i] > 0 else min(best, cc[i])) if not np.isnan(best) else cc[i]
            if not blocked and not np.isnan(aa[i]):
                if (v[i] > 0 and cc[i] < best - mult * aa[i]) or (v[i] < 0 and cc[i] > best + mult * aa[i]):
                    blocked = True
            if blocked:
                res[i] = 0.0
        out[s] = res
    return out


def overlay_time_exit(w, d, bars=10):
    """Time-based exit: hold each trade at most `bars` bars; re-enter only after the rule resets."""
    out = w.copy()
    for s in w.columns:
        age, _ = _entry_state(w[s])
        out[s] = np.where(age >= bars, 0.0, w[s].values)
    return out


def overlay_breakeven(w, d, trigger=1.0, n=14):
    """Break-even stop: once a trade is `trigger` ATR in profit, exit if the close falls back to the entry price."""
    a = _atr(d, n).reindex(columns=w.columns)
    c = d.close.reindex(columns=w.columns)
    out = w.copy()
    for s in w.columns:
        v, cc, aa = w[s].values, c[s].values, a[s].values
        _, ent = _entry_state(w[s])
        res = v.copy()
        armed, blocked = False, False
        for i in range(len(v)):
            if v[i] == 0 or ent[i] == i:
                armed = blocked = False
            if v[i] == 0:
                continue
            e = cc[ent[i]]
            sgn = np.sign(v[i])
            if not np.isnan(aa[i]) and sgn * (cc[i] - e) >= trigger * aa[i]:
                armed = True
            if armed and sgn * (cc[i] - e) <= 0:
                blocked = True
            if blocked:
                res[i] = 0.0
        out[s] = res
    return out


def overlay_scale_in(w, d, steps=3):
    """Pyramiding / anti-martingale: start each trade at 1/steps size and add a step each bar the trade is in
    profit, up to the rule's full size."""
    c = d.close.reindex(columns=w.columns)
    out = w.copy()
    for s in w.columns:
        v, cc = w[s].values, c[s].values
        _, ent = _entry_state(w[s])
        res = np.zeros(len(v))
        lvl = 0
        for i in range(len(v)):
            if v[i] == 0:
                lvl = 0
                continue
            if ent[i] == i:
                lvl = 1
            elif np.sign(v[i]) * (cc[i] - cc[ent[i]]) > 0:
                lvl = min(steps, lvl + 1)
            res[i] = v[i] * lvl / steps
        out[s] = res
    return out


def overlay_scale_out(w, d, target=2.0, n=14):
    """Scale-out / multiple take-profits: halve the position once the trade is `target` ATR in profit."""
    a = _atr(d, n).reindex(columns=w.columns)
    c = d.close.reindex(columns=w.columns)
    out = w.copy()
    for s in w.columns:
        v, cc, aa = w[s].values, c[s].values, a[s].values
        _, ent = _entry_state(w[s])
        res = v.copy()
        half = False
        for i in range(len(v)):
            if v[i] == 0 or ent[i] == i:
                half = False
            if v[i] == 0:
                continue
            if not np.isnan(aa[i]) and np.sign(v[i]) * (cc[i] - cc[ent[i]]) >= target * aa[i]:
                half = True
            if half:
                res[i] = v[i] / 2
        out[s] = res
    return out


def overlay_kelly(w, d, n=126, fraction=0.5):
    """Fractional Kelly sizing on the rule's own past returns: size = fraction x mean / variance (daily), capped
    at full size; a rule losing money over the window is switched off until it recovers."""
    c = d.close.reindex(columns=w.columns)
    r = c.pct_change().fillna(0.0)
    strat = (w.shift(1).fillna(0.0) * r).sum(axis=1)
    mu, var = strat.rolling(n, min_periods=n // 2).mean(), strat.rolling(n, min_periods=n // 2).var()
    f = (fraction * mu / var.replace(0, np.nan)).clip(0, 1).fillna(0.0)
    return w.mul(f, axis=0)


def overlay_atr_size(w, d, risk=0.01, n=14):
    """ATR position sizing: size so one ATR move costs about `risk` of the sleeve (never above full size)."""
    a = (_atr(d, n) / d.close).reindex(columns=w.columns)
    return w * (risk / a.replace(0, np.nan)).clip(upper=1.0).fillna(0.0)


def overlay_atr_filter(w, d, n=14, window=252, pct=0.8):
    """ATR volatility filter: stand aside while ATR (as % of price) is in the top (1-pct) of its past year."""
    a = (_atr(d, n) / d.close).reindex(columns=w.columns)
    rank = a.rolling(window, min_periods=window // 2).rank(pct=True)
    return w.where(~(rank > pct), 0.0)


NEW_OVERLAYS = {"chandelier": overlay_chandelier, "time_exit": overlay_time_exit, "breakeven": overlay_breakeven,
                "scale_in": overlay_scale_in, "scale_out": overlay_scale_out, "kelly": overlay_kelly,
                "atr_size": overlay_atr_size, "atr_filter": overlay_atr_filter}


OVERLAYS.update(NEW_OVERLAYS)
