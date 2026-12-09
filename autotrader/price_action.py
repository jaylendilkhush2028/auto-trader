"""Price-action, smart-money (ICT/SMC) and classic-indicator rules, written as objective, mechanical tests.

Added 2026-12-09 for Jaylen's list of 50 strategy categories. Discretionary chart ideas (support and
resistance, supply and demand, order blocks, fair value gaps, breakers, liquidity sweeps...) are turned
into exact definitions here so the pipeline can test them like any published rule:

- swing high/low (fractal): bar p is a swing high if its high is above the k bars before it and not below
  the k bars after it. It is only KNOWN k bars later (at p+k), and every rule below uses it from then on.
- ATR: 14-bar average true range of PAST bars (shifted one bar), used to size zones and moves.
- entries, stops and targets are checked on bar CLOSES (the engine fills at the next bar), so no rule
  assumes an intrabar fill it could not have had.

Every rule works on any bar size. As a daily family (registered in families.FAMILIES) a rule trades at the
next close like every other family. The same functions are reused as intraday rules ("pa_<name>" in
intraday_rules.RULES): there `reset` marks each session's first bar, open trades are dropped at the close
(flat overnight), and zones/levels from earlier bars stay valid.

All weights are decided with data up to and including bar t only; |weights| sum to at most 1.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .families import _atr, _equal, _sma, _trend_ok, family
from .fomc import FOMC_DATES
from .indicators import rsi
from .strategy import MarketData

NAN = np.nan
PA_RULES: list[str] = []      # rules that also make sense on intraday bars (see intraday_rules_extra)


def pa(fn):
    """Register as a daily family and mark it reusable on intraday bars."""
    PA_RULES.append(fn.__name__)
    return family(fn)


# ---------------------------------------------------------------- shared pieces
def _past_atr(d: MarketData, n=14) -> pd.DataFrame:
    return _atr(d, n).shift(1)


def _sim(c, entry_l, stop_l, tgt_l, entry_s=None, stop_s=None, tgt_s=None, max_hold=0,
         exit_l=None, exit_s=None, trail=None, reset=None) -> np.ndarray:
    """One symbol's position path (+1 / 0 / -1) from per-bar entry signals and the stop/target levels
    set on the entry bar. Exits are checked on closes from the bar after entry; a trailing stop
    (trail = distance) ratchets with the best close since entry. `reset` bars start flat."""
    n = len(c)
    pos = np.zeros(n)
    q, stop, tgt, age, best = 0, NAN, NAN, 0, NAN
    for i in range(n):
        if reset is not None and reset[i]:
            q = 0
        was = q
        if q == 1:
            age += 1
            if trail is not None and not np.isnan(trail[i]):
                best = max(best, c[i])
                stop = max(stop, best - trail[i]) if not np.isnan(stop) else best - trail[i]
            if (c[i] < stop) or (c[i] >= tgt) or (max_hold and age >= max_hold) or (exit_l is not None and exit_l[i]):
                q = 0
        elif q == -1:
            age += 1
            if trail is not None and not np.isnan(trail[i]):
                best = min(best, c[i])
                stop = min(stop, best + trail[i]) if not np.isnan(stop) else best + trail[i]
            if (c[i] > stop) or (c[i] <= tgt) or (max_hold and age >= max_hold) or (exit_s is not None and exit_s[i]):
                q = 0
        if was == 0 and q == 0:
            if entry_l[i]:
                q, stop, tgt, age, best = 1, stop_l[i], tgt_l[i], 0, c[i]
            elif entry_s is not None and entry_s[i]:
                q, stop, tgt, age, best = -1, stop_s[i], tgt_s[i], 0, c[i]
        pos[i] = q
    return pos


def _warmup(w: pd.DataFrame, n: int) -> pd.DataFrame:
    """Zero the first n bars (indicators not formed yet)."""
    w = w.copy()
    w.iloc[: int(n)] = 0.0
    return w


def _arr(x, n):
    return np.full(n, x, dtype=float) if np.isscalar(x) else np.asarray(x, dtype=float)


def _assemble(d: MarketData, per_symbol) -> pd.DataFrame:
    """Run `per_symbol(sym) -> position array` for every column and split the book equally."""
    out = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    for s in d.close.columns:
        out[s] = per_symbol(s)
    return out.fillna(0.0) / max(out.shape[1], 1)


def _reset_arr(reset, n):
    return None if reset is None else np.asarray(reset, dtype=bool)[:n]


def swings(d: MarketData, k=3):
    """Last and previous CONFIRMED swing highs and lows known at each bar (values and bar numbers).
    Bar p is a swing high when high[p] > the k highs before it and >= the k highs after it; that is
    only known at bar p+k, so the value appears from bar p+k on."""
    k = max(1, int(k))
    h, l = d.high, d.low
    bar = pd.DataFrame(np.arange(len(h))[:, None].repeat(h.shape[1], 1), index=h.index, columns=h.columns, dtype=float)
    out = {}
    for name, x, better in (("h", h, lambda a, b: a > b), ("l", l, lambda a, b: a < b)):
        p = x.shift(k)
        if name == "h":
            left, right = x.rolling(k).max().shift(k + 1), x.rolling(k).max()
            flag = (p > left) & (p >= right)
        else:
            left, right = x.rolling(k).min().shift(k + 1), x.rolling(k).min()
            flag = (p < left) & (p <= right)
        val = p.where(flag)
        idx = (bar - k).where(flag)
        out[name + "1"] = val.ffill()
        out[name + "1i"] = idx.ffill()
        # previous swing: the value of the flagged series one flag earlier
        prev_val, prev_idx = val.copy(), idx.copy()
        for col in x.columns:
            m = flag[col].fillna(False).values
            v, ii = val[col].values.copy(), idx[col].values.copy()
            pv, pi = np.full(len(v), NAN), np.full(len(v), NAN)
            fl = np.flatnonzero(m)
            if len(fl) > 1:
                pv[fl[1:]], pi[fl[1:]] = v[fl[:-1]], ii[fl[:-1]]
            prev_val[col], prev_idx[col] = pv, pi
        out[name + "2"] = prev_val.where(flag).ffill()
        out[name + "2i"] = prev_idx.where(flag).ffill()
    return out


def _bullish_fvg(d: MarketData, min_gap_atr=0.0):
    """Three-candle bullish fair value gap completed at bar t: low[t] > high[t-2] (zone high[t-2]..low[t])."""
    atr = _past_atr(d)
    gap = d.low - d.high.shift(2)
    return (gap > 0) & ((gap > min_gap_atr * atr) if min_gap_atr else True), d.high.shift(2), d.low


def _bearish_fvg(d: MarketData, min_gap_atr=0.0):
    atr = _past_atr(d)
    gap = d.low.shift(2) - d.high
    return (gap > 0) & ((gap > min_gap_atr * atr) if min_gap_atr else True), d.high, d.low.shift(2)


# ---------------------------------------------------------------- 1-10 price action
@pa
def sr_bounce(d, n=20, zone=0.5, max_hold=10, trend=0, short=False, reset=None):
    """Support/resistance bounce (Osler, FRBNY 2000: prices tend to reverse at published S/R levels).
    Support = lowest low of the past n bars, resistance = highest high. Buy when a bar dips to within
    `zone` ATR of support and closes back up above it (close > open); stop on a close below support minus
    half an ATR; target resistance. Shorts mirror it at resistance."""
    n = max(2, int(n))
    sup, res = d.low.rolling(n).min().shift(1), d.high.rolling(n).max().shift(1)
    atr = _past_atr(d)
    tr = _trend_ok(d, trend)
    el = (d.low <= sup + zone * atr) & (d.close > sup) & (d.close > d.open) & tr
    es = (d.high >= res - zone * atr) & (d.close < res) & (d.close < d.open)
    if trend:
        es &= ~tr
    N = len(d.close)

    def one(s):
        return _sim(d.close[s].values, el[s].fillna(False).values, (sup - 0.5 * atr)[s].values, res[s].values,
                    es[s].fillna(False).values if short else None, (res + 0.5 * atr)[s].values, sup[s].values,
                    int(max_hold), reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def breakout_volume(d, n=20, vol_mult=1.5, atr_mult=3.0, max_hold=0, short=False, reset=None):
    """Breakout with volume confirmation: close above the n-bar high on volume > vol_mult x its 50-bar
    average; exit on a chandelier stop (atr_mult ATR below the best close). Shorts mirror at the low."""
    n = max(2, int(n))
    hi, lo = d.high.rolling(n).max().shift(1), d.low.rolling(n).min().shift(1)
    vavg = d.volume.rolling(50, min_periods=20).mean().shift(1)
    loud = d.volume > vol_mult * vavg
    atr = _past_atr(d)
    el, es = (d.close > hi) & loud, (d.close < lo) & loud
    N = len(d.close)

    def one(s):
        z = np.full(N, NAN)
        return _sim(d.close[s].values, el[s].fillna(False).values, z, z,
                    es[s].fillna(False).values if short else None, z, z, int(max_hold),
                    trail=(atr_mult * atr)[s].values, reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def breakout_retest(d, n=20, within=10, tol=0.5, rr=2.0, max_hold=20, short=False, reset=None):
    """Break and retest: after a close above the n-bar high (level L), wait up to `within` bars for price
    to come back to L (low within tol ATR of L) and close above it; stop on a close below L - tol ATR;
    target rr x the risk. Shorts mirror a breakdown and retest from below."""
    n, within = max(2, int(n)), max(1, int(within))
    hi, lo = d.high.rolling(n).max().shift(1), d.low.rolling(n).min().shift(1)
    atr = _past_atr(d)
    N = len(d.close)
    rs = _reset_arr(reset, N)

    def one(s):
        c, l, h = d.close[s].values, d.low[s].values, d.high[s].values
        H, Lw, a = hi[s].values, lo[s].values, atr[s].values
        el, es = np.zeros(N, bool), np.zeros(N, bool)
        sl, tl, ss, ts = (np.full(N, NAN) for _ in range(4))
        up_lvl, up_age, dn_lvl, dn_age = NAN, 99999, NAN, 99999
        for i in range(N):
            up_age += 1
            dn_age += 1
            if not np.isnan(up_lvl) and 0 < up_age <= within and not np.isnan(a[i]):
                if l[i] <= up_lvl + tol * a[i] and c[i] > up_lvl:
                    el[i], sl[i] = True, up_lvl - tol * a[i]
                    tl[i] = c[i] + rr * (c[i] - sl[i])
                    up_lvl = NAN
            if not np.isnan(dn_lvl) and 0 < dn_age <= within and not np.isnan(a[i]):
                if h[i] >= dn_lvl - tol * a[i] and c[i] < dn_lvl:
                    es[i], ss[i] = True, dn_lvl + tol * a[i]
                    ts[i] = c[i] - rr * (ss[i] - c[i])
                    dn_lvl = NAN
            if c[i] > H[i]:
                up_lvl, up_age = H[i], 0
            if c[i] < Lw[i]:
                dn_lvl, dn_age = Lw[i], 0
        return _sim(c, el, sl, tl, es if short else None, ss, ts, int(max_hold), reset=rs)
    return _assemble(d, one)


@pa
def trendline(d, k=5, mode="break", tol=0.002, rr=2.0, max_hold=20, short=False, reset=None):
    """Trendlines drawn the mechanical way: through the last two confirmed swing points.
    mode "break": a falling line through two lower swing highs; buy the first close above it, stop on a
    close below the last swing low. mode "bounce": a rising line through two higher swing lows; buy when a
    bar's low touches within tol (fraction) of the line and closes above it, stop on a close below the line
    by tol, target rr x risk. Shorts mirror (rising line broken / falling line rejected)."""
    sw = swings(d, k)
    bar = np.arange(len(d.close))
    N = len(d.close)
    rs = _reset_arr(reset, N)

    def line(v1, i1, v2, i2):
        """Value at each bar of the straight line through (i2, v2) and (i1, v1), extended forward."""
        slope = (v1 - v2) / (i1 - i2).replace(0, np.nan)
        return v1 + slope * (-i1).add(bar, axis=0), slope

    dl, dslope = line(sw["h1"], sw["h1i"], sw["h2"], sw["h2i"])   # through last two swing highs
    ul, uslope = line(sw["l1"], sw["l1i"], sw["l2"], sw["l2i"])   # through last two swing lows
    c, lo, hi = d.close, d.low, d.high
    if mode == "break":
        el = (dslope < 0) & (c > dl) & (c.shift(1) <= dl.shift(1))
        sl, tl = sw["l1"], pd.DataFrame(NAN, index=c.index, columns=c.columns)
        es = (uslope > 0) & (c < ul) & (c.shift(1) >= ul.shift(1))
        ss, ts = sw["h1"], tl
    else:
        el = (uslope > 0) & (lo <= ul * (1 + tol)) & (c > ul)
        sl = ul * (1 - tol)
        tl = c + rr * (c - sl)
        es = (dslope < 0) & (hi >= dl * (1 - tol)) & (c < dl)
        ss = dl * (1 + tol)
        ts = c - rr * (ss - c)

    def one(s):
        return _sim(c[s].values, el[s].fillna(False).values, sl[s].values, tl[s].values,
                    es[s].fillna(False).values if short else None, ss[s].values, ts[s].values, int(max_hold), reset=rs)
    return _assemble(d, one)


@pa
def demand_zone(d, base=0.6, disp=1.5, max_age=60, rr=2.0, max_hold=15, short=False, reset=None):
    """Supply and demand zones: a quiet 'base' bar (range < base ATR) followed by a strong move bar
    (range > disp ATR, closing in its top quarter) marks a demand zone = the base bar's low..high. The
    first time price returns into a fresh zone (low <= zone top, close >= zone bottom) buy; stop on a
    close below the zone; target rr x risk. Zones expire after max_age bars. Supply zones mirror it."""
    atr = _past_atr(d).values
    O, H, L, C = d.open.values, d.high.values, d.low.values, d.close.values
    N = len(d.close)
    rs = _reset_arr(reset, N)

    def one_col(j):
        o, h, l, c, a = O[:, j], H[:, j], L[:, j], C[:, j], atr[:, j]
        el, es = np.zeros(N, bool), np.zeros(N, bool)
        sl, tl, ss, ts = (np.full(N, NAN) for _ in range(4))
        dz, sz = None, None          # (bottom, top, born)
        for i in range(2, N):
            if np.isnan(a[i]) or a[i] <= 0:
                continue
            if dz and i - dz[2] > max_age:
                dz = None
            if sz and i - sz[2] > max_age:
                sz = None
            if dz and i > dz[2] and l[i] <= dz[1] and c[i] >= dz[0]:
                el[i], sl[i] = True, dz[0]
                tl[i] = c[i] + rr * max(c[i] - dz[0], 1e-9)
                dz = None
            elif dz and c[i] < dz[0]:
                dz = None
            if sz and i > sz[2] and h[i] >= sz[0] and c[i] <= sz[1]:
                es[i], ss[i] = True, sz[1]
                ts[i] = c[i] - rr * max(sz[1] - c[i], 1e-9)
                sz = None
            elif sz and c[i] > sz[1]:
                sz = None
            rng, prng = h[i] - l[i], h[i - 1] - l[i - 1]
            if prng < base * a[i] and rng > disp * a[i]:
                if c[i] >= l[i] + 0.75 * rng:
                    dz = (l[i - 1], h[i - 1], i)
                elif c[i] <= l[i] + 0.25 * rng:
                    sz = (l[i - 1], h[i - 1], i)
        return _sim(c, el, sl, tl, es if short else None, ss, ts, int(max_hold), reset=rs)

    out = pd.DataFrame({s: one_col(j) for j, s in enumerate(d.close.columns)}, index=d.close.index)
    return out / max(out.shape[1], 1)


@pa
def market_structure(d, k=3, mode="choch", short=False, reset=None):
    """Market structure with swing points (k-bar fractals). Bullish break = close above the last
    confirmed swing high; bearish break = close below the last confirmed swing low.
    mode "bos": buy a bullish break only when structure is already up (higher high AND higher low).
    mode "choch": buy the first bullish break after a down structure (lower high AND lower low) - the
    change of character. mode "any": buy any bullish break. Exit (or reverse if short) on a bearish break."""
    sw = swings(d, k)
    c = d.close
    up = (sw["h1"] > sw["h2"]) & (sw["l1"] > sw["l2"])
    dn = (sw["h1"] < sw["h2"]) & (sw["l1"] < sw["l2"])
    bull, bear = c > sw["h1"], c < sw["l1"]
    if mode == "bos":
        el, es = bull & up, bear & dn
    elif mode == "choch":
        el, es = bull & dn, bear & up
    else:
        el, es = bull, bear
    N = len(c)
    z = np.full(N, NAN)

    def one(s):
        return _sim(c[s].values, el[s].fillna(False).values, z, z, es[s].fillna(False).values if short else None,
                    z, z, 0, exit_l=bear[s].fillna(False).values, exit_s=bull[s].fillna(False).values,
                    reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def fvg_retrace(d, min_gap=0.1, max_age=20, rr=2.0, max_hold=10, trend=0, short=False, reset=None):
    """Fair value gap: a three-candle gap (low[t] > high[t-2], at least min_gap ATR wide) left by a strong
    up move. Buy the first retrace into the gap (low <= gap top, close >= gap bottom) within max_age bars;
    stop on a close below the gap; target rr x risk. Bearish gaps mirror it for shorts."""
    bf, bbot, btop = _bullish_fvg(d, min_gap)
    sf, sbot, stop_ = _bearish_fvg(d, min_gap)
    tr = _trend_ok(d, trend)
    N = len(d.close)
    rs = _reset_arr(reset, N)

    def one(s):
        c, l, h = d.close[s].values, d.low[s].values, d.high[s].values
        f1, b1, t1 = bf[s].fillna(False).values, bbot[s].values, btop[s].values
        f2, b2, t2 = sf[s].fillna(False).values, sbot[s].values, stop_[s].values
        ok = tr[s].values
        el, es = np.zeros(N, bool), np.zeros(N, bool)
        sl, tl, ss, ts = (np.full(N, NAN) for _ in range(4))
        up, dn = None, None
        for i in range(N):
            if up and i - up[2] > max_age:
                up = None
            if dn and i - dn[2] > max_age:
                dn = None
            if up and i > up[2]:
                if l[i] <= up[1] and c[i] >= up[0]:
                    if ok[i]:
                        el[i], sl[i] = True, up[0]
                        tl[i] = c[i] + rr * max(c[i] - up[0], 1e-9)
                    up = None
                elif c[i] < up[0]:
                    up = None
            if dn and i > dn[2]:
                if h[i] >= dn[0] and c[i] <= dn[1]:
                    es[i], ss[i] = True, dn[1]
                    ts[i] = c[i] - rr * max(dn[1] - c[i], 1e-9)
                    dn = None
                elif c[i] > dn[1]:
                    dn = None
            if f1[i]:
                up = (b1[i], t1[i], i)
            if f2[i]:
                dn = (b2[i], t2[i], i)
        return _sim(c, el, sl, tl, es if short else None, ss, ts, int(max_hold), reset=rs)
    return _assemble(d, one)


def _zone_trades(d, events_l, zones_l, events_s, zones_s, max_age, rr, max_hold, short, reset):
    """Shared engine for block-type setups: an event at bar t defines a zone (bottom, top); buy the first
    return into it (low <= top, close >= bottom) within max_age bars; stop on a close below the bottom;
    target rr x risk. A close through the far side cancels the zone. Shorts mirror it."""
    N = len(d.close)
    rs = _reset_arr(reset, N)

    def one(s):
        c, l, h = d.close[s].values, d.low[s].values, d.high[s].values
        el, es = np.zeros(N, bool), np.zeros(N, bool)
        sl, tl, ss, ts = (np.full(N, NAN) for _ in range(4))
        ev_l, (zb_l, zt_l) = events_l[s], zones_l[s]
        ev_s, (zb_s, zt_s) = events_s[s], zones_s[s]
        up, dn = None, None
        for i in range(N):
            if up and i - up[2] > max_age:
                up = None
            if dn and i - dn[2] > max_age:
                dn = None
            if up and i > up[2]:
                if l[i] <= up[1] and c[i] >= up[0]:
                    el[i], sl[i] = True, up[0]
                    tl[i] = c[i] + rr * max(c[i] - up[0], 1e-9)
                    up = None
                elif c[i] < up[0]:
                    up = None
            if dn and i > dn[2]:
                if h[i] >= dn[0] and c[i] <= dn[1]:
                    es[i], ss[i] = True, dn[1]
                    ts[i] = c[i] - rr * max(dn[1] - c[i], 1e-9)
                    dn = None
                elif c[i] > dn[1]:
                    dn = None
            if ev_l[i] and not np.isnan(zb_l[i]) and zt_l[i] > zb_l[i]:
                up = (zb_l[i], zt_l[i], i)
            if ev_s[i] and not np.isnan(zb_s[i]) and zt_s[i] > zb_s[i]:
                dn = (zb_s[i], zt_s[i], i)
        return _sim(c, el, sl, tl, es if short else None, ss, ts, int(max_hold), reset=rs)
    return _assemble(d, one)


def _last_candle(d, s, color, start, end):
    """Bar number of the last up (color=+1) or down (-1) candle in bars [start, end] of column s, or -1."""
    o, c = d.open[s].values, d.close[s].values
    for j in range(int(end), max(int(start), 0) - 1, -1):
        if (c[j] - o[j]) * color > 0:
            return j
    return -1


def _fvg_between(d, s, start, end, bullish=True):
    """Union (bottom, top) of the fair value gaps completed in bars [start, end], or None."""
    h, l = d.high[s].values, d.low[s].values
    bots, tops = [], []
    for j in range(max(int(start), 2), int(end) + 1):
        if bullish and l[j] > h[j - 2]:
            bots.append(h[j - 2]); tops.append(l[j])
        if not bullish and h[j] < l[j - 2]:
            bots.append(h[j]); tops.append(l[j - 2])
    return (min(bots), max(tops)) if bots else None


@pa
def order_block(d, n=20, disp=1.0, lookback=10, max_age=30, rr=2.0, max_hold=10, require_fvg=False,
                short=False, reset=None):
    """Order block: when a strong bar (body > disp ATR) closes above the n-bar high (break of structure),
    the last down candle in the `lookback` bars before it is the bullish order block (its low..high).
    Buy the first return into the block; stop on a close below it; target rr x risk.
    require_fvg=True keeps only blocks overlapped by a fair value gap left by the same move and trades the
    overlap (the 'unicorn'-style confluence). Shorts mirror it."""
    n = max(2, int(n))
    atr = _past_atr(d)
    body = (d.close - d.open)
    hi, lo = d.high.rolling(n).max().shift(1), d.low.rolling(n).min().shift(1)
    bos_up = (d.close > hi) & (body > disp * atr)
    bos_dn = (d.close < lo) & (-body > disp * atr)
    N = len(d.close)
    ev_l, z_l, ev_s, z_s = {}, {}, {}, {}
    for s in d.close.columns:
        for ev, zz, src, color, bull in ((ev_l, z_l, bos_up, -1, True), (ev_s, z_s, bos_dn, +1, False)):
            e = src[s].fillna(False).values
            bot, top = np.full(N, NAN), np.full(N, NAN)
            for i in np.flatnonzero(e):
                j = _last_candle(d, s, color, i - lookback, i - 1)
                if j < 0:
                    continue
                b, t = d.low[s].values[j], d.high[s].values[j]
                if require_fvg:
                    g = _fvg_between(d, s, j + 2, i, bullish=bull)
                    if not g or g[1] < b or g[0] > t:
                        continue
                    b, t = max(b, g[0]), min(t, g[1])
                bot[i], top[i] = b, t
            ev[s], zz[s] = e & ~np.isnan(bot), (bot, top)
    return _zone_trades(d, ev_l, z_l, ev_s, z_s, max_age, rr, int(max_hold), short, reset)


@pa
def structure_block(d, kind="breaker", k=3, lookback=10, max_age=30, rr=2.0, max_hold=10, require_fvg=False,
                    short=False, reset=None):
    """Breaker and mitigation blocks (ICT), from swing points. A bullish setup is a close above the last
    confirmed swing high. If the swing low before it UNDERCUT the previous swing low (a liquidity sweep),
    the block is a breaker: the last up candle before that sweep low. If the swing low held ABOVE the
    previous one (a failed swing), the block is a mitigation block: the last down candle before that
    higher low. Buy the first return into the block; stop on a close below it; target rr x risk.
    kind="breaker" with require_fvg=True is the ICT 'unicorn': trade only where a fair value gap from the
    break overlaps the breaker. Shorts mirror it."""
    sw = swings(d, k)
    c = d.close
    N = len(c)
    brk_up = (c > sw["h1"]) & (c.shift(1) <= sw["h1"].shift(1))
    brk_dn = (c < sw["l1"]) & (c.shift(1) >= sw["l1"].shift(1))
    ev_l, z_l, ev_s, z_s = {}, {}, {}, {}
    for s in c.columns:
        for ev, zz, brk, bull in ((ev_l, z_l, brk_up, True), (ev_s, z_s, brk_dn, False)):
            e = brk[s].fillna(False).values
            last, prev = (sw["l1"], sw["l2"]) if bull else (sw["h1"], sw["h2"])
            last_i = (sw["l1i"] if bull else sw["h1i"])[s].values
            lv, pv = last[s].values, prev[s].values
            bot, top = np.full(N, NAN), np.full(N, NAN)
            for i in np.flatnonzero(e):
                if np.isnan(lv[i]) or np.isnan(pv[i]) or np.isnan(last_i[i]):
                    continue
                swept = lv[i] < pv[i] if bull else lv[i] > pv[i]
                if (kind == "breaker") != swept:
                    continue
                p = int(last_i[i])
                # breaker: last candle of the move INTO the sweep point (up candle before a low);
                # mitigation: last opposite candle before the failed swing point
                color = (+1 if bull else -1) if kind == "breaker" else (-1 if bull else +1)
                j = _last_candle(d, s, color, p - lookback, p)
                if j < 0:
                    continue
                b, t = d.low[s].values[j], d.high[s].values[j]
                if require_fvg:
                    g = _fvg_between(d, s, p + 2, i, bullish=bull)
                    if not g or g[1] < b or g[0] > t:
                        continue
                    b, t = max(b, g[0]), min(t, g[1])
                bot[i], top[i] = b, t
            ev[s], zz[s] = e & ~np.isnan(bot), (bot, top)
    return _zone_trades(d, ev_l, z_l, ev_s, z_s, max_age, rr, int(max_hold), short, reset)


@pa
def liquidity_sweep(d, n=20, confirm=False, max_hold=5, exit="prev_high", rr=2.0, trend=0, short=False, reset=None):
    """Liquidity sweep / grab reversal: price trades below the n-bar low (where stops sit) but closes back
    above it. confirm=True also needs a bullish close in the top half of the bar. Stop on a close below the
    sweep bar's low; exit on a close above the previous bar's high (exit="prev_high") or at rr x risk.
    Shorts mirror a sweep of the n-bar high."""
    n = max(2, int(n))
    lo, hi = d.low.rolling(n).min().shift(1), d.high.rolling(n).max().shift(1)
    mid = (d.high + d.low) / 2
    el = (d.low < lo) & (d.close > lo) & _trend_ok(d, trend)
    es = (d.high > hi) & (d.close < hi)
    if confirm:
        el &= (d.close > d.open) & (d.close > mid)
        es &= (d.close < d.open) & (d.close < mid)
    c = d.close
    N = len(c)
    if exit == "prev_high":
        tl = ts = pd.DataFrame(NAN, index=c.index, columns=c.columns)
        xl, xs = c > d.high.shift(1), c < d.low.shift(1)
    else:
        tl, ts = c + rr * (c - d.low), c - rr * (d.high - c)
        xl = xs = pd.DataFrame(False, index=c.index, columns=c.columns)

    def one(s):
        return _sim(c[s].values, el[s].fillna(False).values, d.low[s].values, tl[s].values,
                    es[s].fillna(False).values if short else None, d.high[s].values, ts[s].values, int(max_hold),
                    exit_l=xl[s].fillna(False).values, exit_s=xs[s].fillna(False).values, reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def candle_pattern(d, pattern="engulfing", trend=200, hold=5, short=False, reset=None):
    """Candlestick patterns (Nison definitions, made exact): engulfing (a down bar followed by an up bar
    whose body covers it), hammer (pin bar: lower wick >= 2x body, close in the top third), inside_break
    (close above the high of an inside bar's mother bar), morning_star (big down bar, small body that gaps
    lower, up bar closing above the first bar's midpoint). Buy on the pattern bar, stop on a close below
    its low, exit after `hold` bars. Shorts use the mirrored bearish pattern."""
    o, h, l, c = d.open, d.high, d.low, d.close
    body, rng = (c - o), (h - l).replace(0, np.nan)
    atr = _past_atr(d)
    if pattern == "engulfing":
        el = (body.shift(1) < 0) & (body > 0) & (c > o.shift(1)) & (o < c.shift(1))
        es = (body.shift(1) > 0) & (body < 0) & (c < o.shift(1)) & (o > c.shift(1))
    elif pattern == "hammer":
        lw, uw = np.minimum(o, c) - l, h - np.maximum(o, c)
        el = (lw >= 2 * body.abs()) & (c >= l + 2 / 3 * rng) & (rng > 0.5 * atr)
        es = (uw >= 2 * body.abs()) & (c <= l + 1 / 3 * rng) & (rng > 0.5 * atr)
    elif pattern == "inside_break":
        inside = (h.shift(1) < h.shift(2)) & (l.shift(1) > l.shift(2))
        el, es = inside & (c > h.shift(2)), inside & (c < l.shift(2))
    else:  # morning_star / evening_star
        big = body.shift(2).abs() > 0.7 * atr.shift(2)
        small = body.shift(1).abs() < 0.3 * atr.shift(1)
        el = big & (body.shift(2) < 0) & small & ((o + c).shift(1) / 2 < c.shift(2)) & (c > (o + c).shift(2) / 2) & (body > 0)
        es = big & (body.shift(2) > 0) & small & ((o + c).shift(1) / 2 > c.shift(2)) & (c < (o + c).shift(2) / 2) & (body < 0)
    el &= _trend_ok(d, trend)
    if trend:
        es &= ~_trend_ok(d, trend)
    N = len(c)
    z = np.full(N, NAN)

    def one(s):
        return _sim(c[s].values, el[s].fillna(False).values, l[s].values, z,
                    es[s].fillna(False).values if short else None, h[s].values, z, max(1, int(hold)),
                    reset=_reset_arr(reset, N))
    return _assemble(d, one)


# ---------------------------------------------------------------- 11-20 indicators
@pa
def macd_cross(d, fast=12, slow=26, sig=9, zero_filter=False, short=False, reset=None):
    """Plain MACD signal-line crossover (Appel): long while MACD > signal (optionally only above zero);
    short while below if short=True. (macd_trend, the older family, needs MACD > 0 as well.)"""
    m = d.close.ewm(span=fast, adjust=False).mean() - d.close.ewm(span=slow, adjust=False).mean()
    s = m.ewm(span=sig, adjust=False).mean()
    lng = (m > s) & ((m > 0) if zero_filter else True)
    w = lng.astype(float)
    if short:
        w = w - ((m < s) & ((m < 0) if zero_filter else True)).astype(float)
    return w.fillna(0.0) / max(w.shape[1], 1)


@pa
def rsi_divergence(d, n=14, k=3, lookback=40, rsi_max=40, exit=60, max_hold=15, short=False, reset=None):
    """Regular RSI divergence: when a new swing low is confirmed that is LOWER than the previous swing low
    (within `lookback` bars) while RSI at that low is HIGHER than RSI at the previous one, and RSI there is
    below rsi_max, buy. Exit when RSI > exit, on a close below the new low, or after max_hold bars.
    Bearish divergence at swing highs mirrors it for shorts."""
    sw = swings(d, k)
    r = rsi(d.close, int(n))
    N = len(d.close)
    z = np.full(N, NAN)

    def one(s):
        c, R = d.close[s].values, r[s].values
        l1, l2, i1, i2 = (sw[x][s].values for x in ("l1", "l2", "l1i", "l2i"))
        h1, h2, j1, j2 = (sw[x][s].values for x in ("h1", "h2", "h1i", "h2i"))
        el, es = np.zeros(N, bool), np.zeros(N, bool)
        for t in range(1, N):
            if not np.isnan(i1[t]) and (np.isnan(i1[t - 1]) or i1[t] != i1[t - 1]) and not np.isnan(i2[t]):
                a, b = int(i1[t]), int(i2[t])
                if a - b <= lookback and l1[t] < l2[t] and R[a] > R[b] and R[a] < rsi_max and c[t] > l1[t]:
                    el[t] = True
            if not np.isnan(j1[t]) and (np.isnan(j1[t - 1]) or j1[t] != j1[t - 1]) and not np.isnan(j2[t]):
                a, b = int(j1[t]), int(j2[t])
                if a - b <= lookback and h1[t] > h2[t] and R[a] < R[b] and R[a] > 100 - rsi_max and c[t] < h1[t]:
                    es[t] = True
        return _sim(c, el, l1, z, es if short else None, h1, z, int(max_hold),
                    exit_l=R > exit, exit_s=R < 100 - exit, reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def ema_cross(d, fast=12, slow=26, short=False, reset=None):
    """Exponential moving-average crossover: long while EMA(fast) > EMA(slow), short below if short=True."""
    f, s = d.close.ewm(span=fast, adjust=False).mean(), d.close.ewm(span=slow, adjust=False).mean()
    w = (f > s).astype(float) - ((f < s).astype(float) if short else 0.0)
    w[d.close.isna() | s.isna()] = 0.0
    return _warmup(w, slow) / max(w.shape[1], 1)


@pa
def ema_trend(d, n=200, slope=0, short=False, reset=None):
    """Trade in the direction of the n-bar EMA: long while close > EMA (and, if slope > 0, the EMA is higher
    than `slope` bars ago); short below a falling EMA if short=True."""
    e = d.close.ewm(span=n, adjust=False).mean()
    rising = (e > e.shift(int(slope))) if slope else True
    falling = (e < e.shift(int(slope))) if slope else True
    w = ((d.close > e) & rising).astype(float)
    if short:
        w -= ((d.close < e) & falling).astype(float)
    return _warmup(w.fillna(0.0), n) / max(w.shape[1], 1)


def _adx(d, n=14):
    up, dn = d.high.diff(), -d.low.diff()
    pdm = up.where((up > dn) & (up > 0), 0.0)
    ndm = dn.where((dn > up) & (dn > 0), 0.0)
    pc = d.close.shift(1)
    tr = np.maximum(d.high - d.low, np.maximum((d.high - pc).abs(), (d.low - pc).abs()))
    a = 1 / n
    atr = tr.ewm(alpha=a, adjust=False).mean()
    pdi = 100 * pdm.ewm(alpha=a, adjust=False).mean() / atr.replace(0, np.nan)
    ndi = 100 * ndm.ewm(alpha=a, adjust=False).mean() / atr.replace(0, np.nan)
    dx = 100 * (pdi - ndi).abs() / (pdi + ndi).replace(0, np.nan)
    return dx.ewm(alpha=a, adjust=False).mean(), pdi, ndi


@pa
def adx_trend(d, n=14, thr=25, short=False, reset=None):
    """Wilder ADX: long while ADX > thr and +DI > -DI (a strong up trend); short while ADX > thr and -DI > +DI."""
    adx, pdi, ndi = _adx(d, int(n))
    w = ((adx > thr) & (pdi > ndi)).astype(float)
    if short:
        w -= ((adx > thr) & (ndi > pdi)).astype(float)
    return _warmup(w.fillna(0.0), 3 * n) / max(w.shape[1], 1)


@pa
def ichimoku(d, tenkan=9, kijun=26, senkou=52, short=False, reset=None):
    """Ichimoku Kinko Hyo (Hosoda): the cloud at bar t is built from data `kijun` bars earlier (as plotted),
    so nothing looks ahead. Long when close is above the cloud, tenkan > kijun and close > close `kijun` bars
    ago (the lagging-span check); exit on a close below the kijun or into the cloud. Shorts mirror it."""
    mid = lambda n: (d.high.rolling(n).max() + d.low.rolling(n).min()) / 2  # noqa: E731
    t, k = mid(int(tenkan)), mid(int(kijun))
    a = ((t + k) / 2).shift(int(kijun))
    b = mid(int(senkou)).shift(int(kijun))
    top, bot = np.maximum(a, b), np.minimum(a, b)
    c = d.close
    el = (c > top) & (t > k) & (c > c.shift(int(kijun)))
    xl = (c < k) | (c < top)
    es = (c < bot) & (t < k) & (c < c.shift(int(kijun)))
    xs = (c > k) | (c > bot)
    N = len(c)
    z = np.full(N, NAN)

    def one(s):
        return _sim(c[s].values, el[s].fillna(False).values, z, z, es[s].fillna(False).values if short else None,
                    z, z, 0, exit_l=xl[s].fillna(True).values, exit_s=xs[s].fillna(True).values,
                    reset=_reset_arr(reset, N))
    return _assemble(d, one)


def _supertrend_dir(h, l, c, atr, mult):
    n = len(c)
    hl2 = (h + l) / 2
    ub, lb = hl2 + mult * atr, hl2 - mult * atr
    fu, fl = np.full(n, NAN), np.full(n, NAN)
    dr = np.zeros(n)
    for i in range(n):
        if np.isnan(atr[i]):
            continue
        if i == 0 or np.isnan(fu[i - 1]):
            fu[i], fl[i], dr[i] = ub[i], lb[i], 1
            continue
        fu[i] = ub[i] if (ub[i] < fu[i - 1] or c[i - 1] > fu[i - 1]) else fu[i - 1]
        fl[i] = lb[i] if (lb[i] > fl[i - 1] or c[i - 1] < fl[i - 1]) else fl[i - 1]
        if dr[i - 1] >= 0:
            dr[i] = -1 if c[i] < fl[i] else 1
        else:
            dr[i] = 1 if c[i] > fu[i] else -1
    return dr


@pa
def supertrend(d, n=10, mult=3.0, short=False, reset=None):
    """Supertrend (Seban): ATR bands around the bar midpoint that only ratchet in the trend's direction;
    long while price is above the lower band (trend up), short below the upper band if short=True."""
    atr = d.high.sub(d.low).combine(d.high.sub(d.close.shift(1)).abs(), np.maximum).combine(
        d.low.sub(d.close.shift(1)).abs(), np.maximum).ewm(alpha=1 / int(n), adjust=False, min_periods=int(n)).mean()
    out = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    for s in d.close.columns:
        dr = _supertrend_dir(d.high[s].values, d.low[s].values, d.close[s].values, atr[s].values, mult)
        out[s] = np.where(dr > 0, 1.0, -1.0 if short else 0.0) * (~np.isnan(atr[s].values))
    return out / max(out.shape[1], 1)


# ---------------------------------------------------------------- 28-29 SMC extras
@pa
def displacement(d, k=1.5, body=0.7, hold=5, trend=0, short=False, reset=None):
    """Displacement: a bar with range > k ATR, a body over `body` of its range and a close in the direction
    of the move signals aggressive (institutional) buying. Buy it, hold `hold` bars, stop on a close below the
    bar's midpoint. Down displacement mirrors it for shorts."""
    atr = _past_atr(d)
    rng = (d.high - d.low)
    b = d.close - d.open
    strong = (rng > k * atr) & (b.abs() > body * rng)
    el = strong & (b > 0) & _trend_ok(d, trend)
    es = strong & (b < 0)
    mid = (d.high + d.low) / 2
    N = len(d.close)
    z = np.full(N, NAN)

    def one(s):
        return _sim(d.close[s].values, el[s].fillna(False).values, mid[s].values, z,
                    es[s].fillna(False).values if short else None, mid[s].values, z, max(1, int(hold)),
                    reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def premium_discount(d, n=50, entry=0.3, exit=0.7, trend=200, max_hold=30, short=False, reset=None):
    """Premium/discount (ICT dealing range): the range is the past n-bar high/low, equilibrium is its middle.
    In an uptrend (close above its `trend`-bar average) buy in deep discount (below `entry` of the range) and
    sell in premium (above `exit`); a close below the range low stops the trade. Shorts mirror it in a
    downtrend."""
    n = max(2, int(n))
    hi, lo = d.high.rolling(n).max().shift(1), d.low.rolling(n).min().shift(1)
    pos = (d.close - lo) / (hi - lo).replace(0, np.nan)
    up = _trend_ok(d, trend)
    el = (pos < entry) & up
    es = (pos > 1 - entry) & ~up if trend else (pos > 1 - entry)
    N = len(d.close)
    z = np.full(N, NAN)

    def one(s):
        return _sim(d.close[s].values, el[s].fillna(False).values, lo[s].values, z,
                    es[s].fillna(False).values if short else None, hi[s].values, z, int(max_hold),
                    exit_l=(pos[s] > exit).values, exit_s=(pos[s] < 1 - exit).values, reset=_reset_arr(reset, N))
    return _assemble(d, one)


# ---------------------------------------------------------------- 32-36, 43 quantitative
@pa
def regression_channel(d, n=50, k=2.0, min_slope=0.0, max_hold=20, short=False, reset=None):
    """Linear regression channel: fit a straight line to the last n closes; the channel is k residual standard
    deviations around it. Buy a close below the lower channel while the line rises (slope per bar, as a
    fraction of price, above min_slope); exit at the line. Shorts sell the upper channel of a falling line."""
    n = max(3, int(n))
    y = d.close
    # least-squares line over each window with a LOCAL x (0..n-1): a fixed linear filter, so it stays exact
    # even on a million intraday bars (global-x running sums lose all precision there)
    u = np.arange(n, dtype=float) - (n - 1) / 2
    suu = float((u * u).sum())
    S, F, D = (np.full(y.shape, NAN) for _ in range(3))
    for j, s in enumerate(y.columns):
        v = y[s].values.astype(float)
        if len(v) < n:
            continue
        b = np.convolve(v, u[::-1], "valid") / suu
        mu = np.convolve(v, np.ones(n), "valid") / n
        s2 = np.convolve(v * v, np.ones(n), "valid")
        sse = s2 - n * mu * mu - b * b * suu
        S[n - 1:, j], F[n - 1:, j] = b, mu + b * (n - 1) / 2
        D[n - 1:, j] = np.sqrt(np.clip(sse / n, 0, None))
    slope, fit, sd = (pd.DataFrame(x, index=y.index, columns=y.columns) for x in (S, F, D))
    rel = slope / y
    el = (y < fit - k * sd) & (rel > min_slope)
    es = (y > fit + k * sd) & (rel < -min_slope)
    N = len(y)
    z = np.full(N, NAN)

    def one(s):
        return _sim(y[s].values, el[s].fillna(False).values, z, fit[s].values,
                    es[s].fillna(False).values if short else None, z, fit[s].values, int(max_hold),
                    reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def bb_squeeze(d, n=20, k=2.0, pct=0.2, window=126, recent=5, short=False, reset=None):
    """Bollinger Band squeeze (Bollinger 2001; Carter's TTM squeeze): when band width has been in its lowest
    `pct` of the past `window` bars within the last `recent` bars, buy a close above the upper band; exit on a
    close below the middle band. Downside breakouts mirror it for shorts."""
    n = max(2, int(n))
    m, sd = _sma(d.close, n), d.close.rolling(n).std()
    width = (2 * k * sd) / m
    rank = width.rolling(int(window), min_periods=max(20, int(window) // 2)).rank(pct=True)
    squeezed = (rank <= pct).astype(float).rolling(max(1, int(recent))).max() > 0
    el = squeezed & (d.close > m + k * sd)
    es = squeezed & (d.close < m - k * sd)
    N = len(d.close)
    z = np.full(N, NAN)

    def one(s):
        return _sim(d.close[s].values, el[s].fillna(False).values, z, z, es[s].fillna(False).values if short else None,
                    z, z, 0, exit_l=(d.close[s] < m[s]).values, exit_s=(d.close[s] > m[s]).values,
                    reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def grid_ladder(d, n=20, step=0.02, levels=5, trend=0, reset=None):
    """Grid trading, long-only and bounded: when flat, the grid centre is the n-bar average. A level is
    bought each time price closes `step` (fraction) further below the centre, up to `levels` levels (each
    level = 1/levels of the sleeve), and each level is sold when price closes one step above its buy price.
    The centre stays fixed until the grid is empty again. Optional trend filter for new buys."""
    n, levels = max(2, int(n)), max(1, int(levels))
    anchor = _sma(d.close, n)
    tr = _trend_ok(d, trend)
    N = len(d.close)
    rs = _reset_arr(reset, N)

    def one(s):
        c, a, ok = d.close[s].values, anchor[s].values, tr[s].values
        held = np.zeros(levels + 1, bool)
        centre = NAN
        out = np.zeros(N)
        for i in range(N):
            if rs is not None and rs[i]:
                held[:] = False
            if not held.any():
                centre = a[i]
            if np.isnan(centre):
                continue
            for j in range(1, levels + 1):
                buy, sell = centre * (1 - j * step), centre * (1 - (j - 1) * step)
                if held[j] and c[i] >= sell:
                    held[j] = False
                elif not held[j] and c[i] <= buy and ok[i]:
                    held[j] = True
            out[i] = held.sum() / levels
        return out
    return _assemble(d, one)


@family
def stat_arb_residual(d, market="SPY", n=60, entry=1.25, exit=0.5, hedge=True, short=False, risky=None):
    """Avellaneda & Lee (Quant. Finance 2010) ETF statistical arbitrage: regress each ETF's daily returns on
    the market's over the past n days, cumulate the residuals, and compute the s-score (how many standard
    deviations the residual 'price' sits from its n-day mean). Buy when s < -entry, close when s > -exit;
    hedge=True shorts beta x market against each long so only the residual is held. short=True also sells
    s > entry (closing at s < exit). Each name gets an equal share of the book."""
    if market not in d.close.columns:
        return pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    names = [s for s in (risky or d.close.columns) if s != market and s in d.close.columns]
    r = d.close.pct_change()
    rm = r[market]
    out = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    if not names:
        return out
    var = rm.rolling(n).var()
    share = 1.0 / len(names)
    for s in names:
        beta = r[s].rolling(n).cov(rm) / var
        resid = (r[s] - beta.shift(1) * rm).fillna(0.0)
        cum = resid.cumsum()
        sc = (cum - cum.rolling(n).mean()) / cum.rolling(n).std()
        z = np.full(len(sc), NAN)
        pos = _sim(sc.values, (sc < -entry).values, z, z, (sc > entry).values if short else None, z, z, 0,
                   exit_l=(sc > -exit).values, exit_s=(sc < exit).values)
        b = beta.clip(-2, 2).fillna(1.0).values if hedge else np.zeros(len(sc))
        size = share / (1 + np.abs(b))
        out[s] += pos * size
        out[market] -= pos * size * b
    return out.fillna(0.0)


@family
def pairs_ols(d, a="XLK", b="QQQ", n=60, entry=2.0, exit=0.5, long_only=False, max_hold=30):
    """Pairs trading with a rolling hedge ratio (Engle-Granger style, Vidyamurthy 2004; Gatev, Goetzmann &
    Rouwenhorst RFS 2006 for the evidence): spread = log(a) - beta*log(b) with beta from an n-day regression;
    buy the spread (long a, short beta*b) when its z-score < -entry, sell it above +entry, close inside +-exit.
    long_only=True buys only the cheap leg."""
    if a not in d.close.columns or b not in d.close.columns:
        return pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    la, lb = np.log(d.close[a]), np.log(d.close[b])
    beta = la.rolling(n).cov(lb) / lb.rolling(n).var()
    spread = la - beta * lb
    zs = (spread - spread.rolling(n).mean()) / spread.rolling(n).std()
    z = np.full(len(zs), NAN)
    pos = _sim(zs.values, (zs < -entry).values, z, z, (zs > entry).values, z, z, int(max_hold),
               exit_l=(zs > -exit).values, exit_s=(zs < exit).values)
    bb = beta.clip(0.2, 5).fillna(1.0).values
    out = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    if long_only:
        out[a] = np.where(pos > 0, 1.0, 0.0)
        out[b] = np.where(pos < 0, 1.0, 0.0)
    else:
        out[a] = pos / (1 + bb)
        out[b] = -pos * bb / (1 + bb)
    return out.fillna(0.0)


# ---------------------------------------------------------------- 48 news / macro announcements
def nfp_dates(start="2005-01-01", end="2027-12-31") -> pd.DatetimeIndex:
    """US Employment Situation release dates by the BLS rule: the third Friday after the end of the
    reference week (the Sunday-Saturday week holding the 12th). When that lands on Jan 2-4 the BLS
    releases a week later. Rare exceptions (shutdowns, holiday shifts) are not modelled."""
    out = []
    for m in pd.period_range(start, end, freq="M"):
        d12 = pd.Timestamp(m.year, m.month, 12)
        sat = d12 + pd.Timedelta(days=(5 - d12.dayofweek) % 7)       # Saturday ending the reference week
        fri = sat + pd.Timedelta(days=6) + pd.Timedelta(days=14)        # third Friday after it
        if fri.month == 1 and fri.day <= 4:
            fri += pd.Timedelta(days=7)
        if fri.month == 7 and fri.day == 4:          # Independence Day: released the Thursday before
            fri -= pd.Timedelta(days=1)
        out.append(fri)
    return pd.DatetimeIndex(out)


@family
def macro_announcement(d, events=("nfp", "fomc"), pre=0):
    """Savor & Wilson (JFQA 2013): stock returns and Sharpe ratios are far higher on days when employment,
    inflation and FOMC news is scheduled. Hold the ETFs only over announcement days (bought at the prior
    close); pre=1 also holds the day before. Employment dates follow the BLS rule (nfp_dates), FOMC dates
    the Fed calendar (autotrader/fomc.py)."""
    idx = d.close.index
    days = pd.DatetimeIndex([])
    if "nfp" in events:
        days = days.union(nfp_dates(str(idx.min().year - 1), str(idx.max().year + 1)))
    if "fomc" in events:
        days = days.union(FOMC_DATES)
    # weight at close t is held over t+1: hold when the next scheduled session (from the exchange calendar,
    # not from future data) is an announcement day; pre=1 also when the session after that is one
    from .indicators import next_trading_day
    nd = next_trading_day(idx.normalize())
    hold = pd.Series(nd.normalize().isin(days), index=idx)
    if pre:
        hold = hold | pd.Series(next_trading_day(nd).normalize().isin(days), index=idx)
    w =pd.DataFrame(np.repeat(hold.values[:, None].astype(float), d.close.shape[1], axis=1), index=idx,
                     columns=d.close.columns)
    return w / max(w.shape[1], 1)



# more rule modules for Jaylen's 500-category list; imported here (not in families.py) so either import
# order works without a circular-import failure
from . import indicator_rules  # noqa: E402,F401  (registers its families and overlays itself)
from . import pattern_rules  # noqa: E402,F401
from . import flow_rules  # noqa: E402,F401
from . import stat_rules  # noqa: E402,F401
