"""Wyckoff / Volume Spread Analysis, more ICT/smart-money models, composite volume profile, SMT divergence,
the weekly profile, and volatility-risk-premium timing (categories 201-300, 357-380 of Jaylen's list).

Volume-based ideas use bar volume only: true order flow (bid/ask delta, footprint, DOM, tape) needs tick
and quote data with the aggressor side, which we don't have, so those categories are documented as not
testable rather than approximated under their names.

Every rule uses bars up to t only; positions are split equally across symbols (SMT trades its first symbol).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .families import _atr, _sma, _trend_ok, family
from .price_action import NAN, _assemble, _bearish_fvg, _bullish_fvg, _reset_arr, _sim, _zone_trades, pa, swings
from .strategy import MarketData


# ---------------------------------------------------------------- Wyckoff / VSA
def _vsa(d: MarketData):
    a = _atr(d, 14).shift(1)
    spread = d.high - d.low
    rel_sp = spread / a
    rel_v = d.volume / d.volume.rolling(50, min_periods=20).mean().shift(1)
    cl = (d.close - d.low) / spread.replace(0, np.nan)
    up, dn = d.close > d.close.shift(1), d.close < d.close.shift(1)
    return a, rel_sp, rel_v, cl, up, dn


@pa
def vsa_signal(d, signal="stopping_volume", n=20, hold=10, short=False, reset=None):
    """Volume Spread Analysis bars (Tom Williams, 'Master the Markets' 1993; Wyckoff method), bar volume vs
    its 50-bar average (rel_v) and range vs ATR (rel_sp):
    selling_climax: down bar, rel_v > 2, rel_sp > 1.5, closing in its upper half after a decline -> buy.
    buying_climax: mirror -> sell (short=True).
    stopping_volume: down bar on rel_v > 1.5 closing in its upper half -> buy.
    no_supply: narrow (rel_sp < 0.7) down bar on volume below the previous two bars, in an uptrend -> buy.
    no_demand: narrow up bar on volume below the previous two bars, in a downtrend -> sell.
    absorption / effort_vs_result: rel_v > 2 but rel_sp < 0.7 (big effort, little result) after a 5-bar decline
    -> buy (mirror after a rise -> sell).
    exhaustion: after 5 straight down closes, the highest volume of n bars closing in its upper half -> buy.
    volume_divergence: a new n-bar low on volume below average -> buy (weak selling); mirror at highs.
    Exit after `hold` bars or on a close below the signal bar's low (above its high for shorts)."""
    a, rs_, rv, cl, up, dn = _vsa(d)
    c = d.close
    below = c < _sma(c, 50)
    above = ~below
    v = d.volume
    quiet = (v < v.shift(1)) & (v < v.shift(2))
    fell5 = c < c.shift(5)
    rose5 = c > c.shift(5)
    if signal == "selling_climax":
        el = dn & (rv > 2) & (rs_ > 1.5) & (cl > 0.5) & below
        es = up & (rv > 2) & (rs_ > 1.5) & (cl < 0.5) & above
    elif signal == "buying_climax":
        es = up & (rv > 2) & (rs_ > 1.5) & (cl < 0.5) & above
        el = dn & (rv > 2) & (rs_ > 1.5) & (cl > 0.5) & below
    elif signal == "stopping_volume":
        el = dn & (rv > 1.5) & (cl > 0.5)
        es = up & (rv > 1.5) & (cl < 0.5)
    elif signal in ("no_supply", "no_demand"):
        el = dn & (rs_ < 0.7) & quiet & above
        es = up & (rs_ < 0.7) & quiet & below
    elif signal in ("absorption", "effort_vs_result"):
        el = (rv > 2) & (rs_ < 0.7) & fell5
        es = (rv > 2) & (rs_ < 0.7) & rose5
    elif signal == "exhaustion":
        down5 = dn.astype(int).rolling(5).sum() == 5
        up5 = up.astype(int).rolling(5).sum() == 5
        topv = v >= v.rolling(int(n)).max()
        el = down5 & topv & (cl > 0.5)
        es = up5 & topv & (cl < 0.5)
    elif signal == "volume_divergence":
        el = (d.low < d.low.rolling(int(n)).min().shift(1)) & (rv < 1)
        es = (d.high > d.high.rolling(int(n)).max().shift(1)) & (rv < 1)
    else:
        raise ValueError(signal)
    N = len(c)
    z = np.full(N, NAN)

    def one(s):
        return _sim(c[s].values, el[s].fillna(False).values, d.low[s].values, z,
                    es[s].fillna(False).values if short else None, d.high[s].values, z, max(1, int(hold)),
                    reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def wyckoff(d, event="spring", n=40, width=6.0, max_hold=30, short=False, reset=None):
    """Wyckoff events on a trading range = the past n bars when that range is narrower than `width` ATR.
    spring: price breaks below the range low on no more than average volume and closes back inside -> buy,
    stop below the spring low, target the range high. upthrust: the mirror at the range high -> sell.
    sos (sign of strength): a wide (rel_sp > 1.2) close above the range high on rel_v > 1.5 -> buy, stop at the
    range middle. sow: the mirror. lps (last point of support): after an SOS within the last 20 bars, the first
    pullback to a higher low on below-average volume that closes up -> buy, stop below the range high.
    lpsy: the mirror after an SOW. (Wyckoff accumulation/distribution schematics, Pruden 'The Three Skills of
    Top Trading' 2007.)"""
    a, rs_, rv, cl, up, dn = _vsa(d)
    n = max(5, int(n))
    hi, lo = d.high.rolling(n).max().shift(1), d.low.rolling(n).min().shift(1)
    ranging = (hi - lo) < width * a
    c = d.close
    mid = (hi + lo) / 2
    z = pd.DataFrame(NAN, index=c.index, columns=c.columns)
    if event in ("spring", "upthrust"):
        el = ranging & (d.low < lo) & (c > lo) & (rv <= 1.0)
        es = ranging & (d.high > hi) & (c < hi) & (rv <= 1.0)
        sl, ss, tl, ts = d.low, d.high, hi, lo
    elif event in ("sos", "sow"):
        el = ranging & (c > hi) & (rs_ > 1.2) & (rv > 1.5)
        es = ranging & (c < lo) & (rs_ > 1.2) & (rv > 1.5)
        sl, ss, tl, ts = mid, mid, z, z
    elif event in ("lps", "lpsy"):
        sos = (ranging & (c > hi) & (rs_ > 1.2) & (rv > 1.5)).astype(float)
        sow = (ranging & (c < lo) & (rs_ > 1.2) & (rv > 1.5)).astype(float)
        sos_lvl = hi.where(sos > 0).ffill(limit=20)
        sow_lvl = lo.where(sow > 0).ffill(limit=20)
        recent_sos = sos.rolling(20).max().shift(1) > 0
        recent_sow = sow.rolling(20).max().shift(1) > 0
        el = recent_sos & (d.low < d.low.shift(1)) & (d.low > sos_lvl * 0.98) & (rv < 1) & (c > d.open)
        es = recent_sow & (d.high > d.high.shift(1)) & (d.high < sow_lvl * 1.02) & (rv < 1) & (c < d.open)
        sl, ss, tl, ts = sos_lvl * 0.98, sow_lvl * 1.02, z, z
    else:
        raise ValueError(event)
    if event in ("upthrust", "sow", "lpsy") and not short:
        short = True
        el = el & False
    N = len(c)

    def one(s):
        return _sim(c[s].values, el[s].fillna(False).values, sl[s].values, tl[s].values,
                    es[s].fillna(False).values if short else None, ss[s].values, ts[s].values, int(max_hold),
                    reset=_reset_arr(reset, N))
    return _assemble(d, one)


# ---------------------------------------------------------------- ICT extras (201-250)
@pa
def ict_zone(d, model="ifvg", k=3, max_age=30, rr=2.0, max_hold=10, entry="edge", tol=0.1, short=False, reset=None):
    """More ICT entry zones, all bought on the first return into the zone (stop on a close through it, target
    rr x risk); shorts mirror them.
    ifvg (inversion fair value gap): a bearish gap that price later closes ABOVE flips to support.
    bpr (balanced price range): a bullish gap overlapping a bearish gap from the previous 10 bars; trade the
    overlap in the direction of the newer gap.
    rejection: a confirmed swing low whose bar has a lower wick >= 2x its body; zone = body low..wick low.
    propulsion: a bullish bar that trades into the previous bar's range and closes above its high; zone = its
    lower half (it 'propels' price).
    entry="mid" waits for the zone's midpoint (consequent encroachment / mean threshold)."""
    c, o, h, l = d.close, d.open, d.high, d.low
    N = len(c)
    ev_l, z_l, ev_s, z_s = {}, {}, {}, {}
    bf, bbot, btop = _bullish_fvg(d, 0.0)
    sf, sbot, stop_ = _bearish_fvg(d, 0.0)
    sw = swings(d, k) if model == "rejection" else None
    for s in c.columns:
        e1, e2 = np.zeros(N, bool), np.zeros(N, bool)
        b1, t1, b2, t2 = (np.full(N, NAN) for _ in range(4))
        cc, oo, hh, ll = c[s].values, o[s].values, h[s].values, l[s].values
        if model == "ifvg":
            open_bear, open_bull = [], []
            f1, f2 = bf[s].fillna(False).values, sf[s].fillna(False).values
            for i in range(N):
                for g in list(open_bear):
                    if cc[i] > g[1]:
                        e1[i], b1[i], t1[i] = True, g[0], g[1]
                        open_bear.remove(g)
                    elif i - g[2] > max_age:
                        open_bear.remove(g)
                for g in list(open_bull):
                    if cc[i] < g[0]:
                        e2[i], b2[i], t2[i] = True, g[0], g[1]
                        open_bull.remove(g)
                    elif i - g[2] > max_age:
                        open_bull.remove(g)
                if f2[i]:
                    open_bear.append((sbot[s].values[i], stop_[s].values[i], i))
                if f1[i]:
                    open_bull.append((bbot[s].values[i], btop[s].values[i], i))
        elif model == "bpr":
            f1, f2 = bf[s].fillna(False).values, sf[s].fillna(False).values
            last_bull, last_bear = None, None
            for i in range(N):
                if f1[i]:
                    if last_bear and i - last_bear[2] <= 10:
                        lo_, hi_ = max(bbot[s].values[i], last_bear[0]), min(btop[s].values[i], last_bear[1])
                        if lo_ < hi_:
                            e1[i], b1[i], t1[i] = True, lo_, hi_
                    last_bull = (bbot[s].values[i], btop[s].values[i], i)
                if f2[i]:
                    if last_bull and i - last_bull[2] <= 10:
                        lo_, hi_ = max(sbot[s].values[i], last_bull[0]), min(stop_[s].values[i], last_bull[1])
                        if lo_ < hi_:
                            e2[i], b2[i], t2[i] = True, lo_, hi_
                    last_bear = (sbot[s].values[i], stop_[s].values[i], i)
        elif model == "rejection":
            li, hi_i = sw["l1i"][s].values, sw["h1i"][s].values
            for i in range(1, N):
                if not np.isnan(li[i]) and li[i] != li[i - 1]:
                    p = int(li[i])
                    body_lo = min(oo[p], cc[p])
                    if body_lo - ll[p] >= 2 * abs(cc[p] - oo[p]) and body_lo > ll[p]:
                        e1[i], b1[i], t1[i] = True, ll[p], body_lo
                if not np.isnan(hi_i[i]) and hi_i[i] != hi_i[i - 1]:
                    p = int(hi_i[i])
                    body_hi = max(oo[p], cc[p])
                    if hh[p] - body_hi >= 2 * abs(cc[p] - oo[p]) and hh[p] > body_hi:
                        e2[i], b2[i], t2[i] = True, body_hi, hh[p]
        elif model == "propulsion":
            for i in range(2, N):
                if cc[i] > oo[i] and ll[i] <= hh[i - 1] and ll[i] >= ll[i - 1] and cc[i] > hh[i - 1]:
                    e1[i], b1[i], t1[i] = True, ll[i], (ll[i] + hh[i]) / 2
                if cc[i] < oo[i] and hh[i] >= ll[i - 1] and hh[i] <= hh[i - 1] and cc[i] < ll[i - 1]:
                    e2[i], b2[i], t2[i] = True, (ll[i] + hh[i]) / 2, hh[i]
        else:
            raise ValueError(model)
        if entry == "mid":
            t1 = (b1 + t1) / 2
            b2 = (b2 + t2) / 2
        ev_l[s], z_l[s], ev_s[s], z_s[s] = e1, (b1, t1), e2, (b2, t2)
    return _zone_trades(d, ev_l, z_l, ev_s, z_s, int(max_age), rr, int(max_hold), short, reset)


@pa
def liquidity_pool(d, k=3, tol=0.1, mode="sweep", max_hold=10, rr=2.0, short=False, reset=None):
    """Equal highs/lows as liquidity pools (relative equal highs/lows, buy-side/sell-side liquidity).
    Two consecutive confirmed swing lows within `tol` ATR of each other form a sell-side pool.
    mode "sweep" (raid / grab / inducement): a bar trades below the pool and closes back above it -> buy, stop
    below the bar, target rr x risk. mode "run": a close through the pool continues -> sell the break of equal
    lows (short) / buy the break of equal highs, held with a 3 ATR trailing stop."""
    sw = swings(d, k)
    a = _atr(d, 14).shift(1)
    c = d.close
    eq_lo = ((sw["l1"] - sw["l2"]).abs() <= tol * a)
    eq_hi = ((sw["h1"] - sw["h2"]).abs() <= tol * a)
    pool_lo = np.minimum(sw["l1"], sw["l2"]).where(eq_lo)
    pool_hi = np.maximum(sw["h1"], sw["h2"]).where(eq_hi)
    N = len(c)
    z = np.full(N, NAN)
    if mode == "sweep":
        el = (d.low < pool_lo) & (c > pool_lo)
        es = (d.high > pool_hi) & (c < pool_hi)
        sl, ss = d.low, d.high
        tl, ts = c + rr * (c - d.low), c - rr * (d.high - c)

        def one(s):
            return _sim(c[s].values, el[s].fillna(False).values, sl[s].values, tl[s].values,
                        es[s].fillna(False).values if short else None, ss[s].values, ts[s].values, int(max_hold),
                        reset=_reset_arr(reset, N))
    else:
        el = (c > pool_hi) & (c.shift(1) <= pool_hi.shift(1))
        es = (c < pool_lo) & (c.shift(1) >= pool_lo.shift(1))

        def one(s):
            return _sim(c[s].values, el[s].fillna(False).values, z, z, es[s].fillna(False).values if short else None,
                        z, z, int(max_hold), trail=(3 * a)[s].values, reset=_reset_arr(reset, N))
    return _assemble(d, one)


@pa
def ict_2022(d, n=20, k=2, window=10, rr=2.0, max_hold=15, short=False, reset=None):
    """ICT 2022 mentorship model / market maker buy model: (1) sell-side liquidity is taken (a low below the
    n-bar low), (2) within `window` bars a market structure shift - a close above the last confirmed (k-bar)
    swing high, (3) entry on the first retrace into a bullish fair value gap formed after the sweep; stop below
    the sweep low, target rr x risk. Shorts mirror it (market maker sell model)."""
    c, h, l = d.close, d.high, d.low
    lo_n, hi_n = l.rolling(int(n)).min().shift(1), h.rolling(int(n)).max().shift(1)
    sw = swings(d, k)
    bf, bbot, btop = _bullish_fvg(d, 0.0)
    sf, sbot, stop_ = _bearish_fvg(d, 0.0)
    N = len(c)
    rs = _reset_arr(reset, N)

    def one(s):
        cc, hh, ll = c[s].values, h[s].values, l[s].values
        L, H, sh, slw = lo_n[s].values, hi_n[s].values, sw["h1"][s].values, sw["l1"][s].values
        f1, f2 = bf[s].fillna(False).values, sf[s].fillna(False).values
        el, es = np.zeros(N, bool), np.zeros(N, bool)
        sl, tl, ss, ts = (np.full(N, NAN) for _ in range(4))
        bull = bear = None   # state dicts
        for i in range(N):
            if ll[i] < L[i]:
                bull = {"t": i, "low": ll[i], "mss": False, "gap": None}
            if hh[i] > H[i]:
                bear = {"t": i, "high": hh[i], "mss": False, "gap": None}
            if bull:
                if i - bull["t"] > window + max_hold:
                    bull = None
                else:
                    bull["low"] = min(bull["low"], ll[i])
                    if not bull["mss"] and i - bull["t"] <= window and cc[i] > sh[i]:
                        bull["mss"] = True
                    if f1[i] and i > bull["t"]:
                        bull["gap"] = (bbot[s].values[i], btop[s].values[i], i)
                    g = bull["gap"]
                    if bull["mss"] and g and i > g[2] and ll[i] <= g[1] and cc[i] >= g[0]:
                        el[i], sl[i] = True, bull["low"]
                        tl[i] = cc[i] + rr * max(cc[i] - bull["low"], 1e-9)
                        bull = None
            if bear:
                if i - bear["t"] > window + max_hold:
                    bear = None
                else:
                    bear["high"] = max(bear["high"], hh[i])
                    if not bear["mss"] and i - bear["t"] <= window and cc[i] < slw[i]:
                        bear["mss"] = True
                    if f2[i] and i > bear["t"]:
                        bear["gap"] = (sbot[s].values[i], stop_[s].values[i], i)
                    g = bear["gap"]
                    if bear["mss"] and g and i > g[2] and hh[i] >= g[0] and cc[i] <= g[1]:
                        es[i], ss[i] = True, bear["high"]
                        ts[i] = cc[i] - rr * max(bear["high"] - cc[i], 1e-9)
                        bear = None
        return _sim(cc, el, sl, tl, es if short else None, ss, ts, int(max_hold), reset=rs)
    return _assemble(d, one)


@family
def smt_divergence(d, a="SPY", b="QQQ", n=20, hold=5, short=False):
    """SMT / intermarket divergence (ICT; Murphy 'Intermarket Analysis'): when `a` makes a new n-bar low but its
    correlated partner `b` does not, selling is not confirmed - buy `a` for `hold` bars (stop below the new low).
    The mirror at highs is sold if short=True."""
    if a not in d.close.columns or b not in d.close.columns:
        return pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    la, lb = d.low[a], d.low[b]
    ha, hb = d.high[a], d.high[b]
    new_lo_a = la < la.rolling(int(n)).min().shift(1)
    new_lo_b = lb < lb.rolling(int(n)).min().shift(1)
    new_hi_a = ha > ha.rolling(int(n)).max().shift(1)
    new_hi_b = hb > hb.rolling(int(n)).max().shift(1)
    el = (new_lo_a & ~new_lo_b).values
    es = (new_hi_a & ~new_hi_b).values
    c = d.close[a].values
    z = np.full(len(c), NAN)
    pos = _sim(c, el, la.values, z, es if short else None, ha.values, z, max(1, int(hold)))
    out = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    out[a] = pos
    return out


@family
def weekly_profile(d, day=1, trend=20):
    """ICT weekly profile ('the low of the week forms early in a bullish week'): on Tuesday's close (day=1;
    0 = Monday) buy if the week so far is down while the weekly trend is up (close above its `trend`-week
    average), hold to Friday's close."""
    idx = d.close.index
    wk = idx.to_period("W")
    wk_open = d.open.groupby(wk).transform("first")
    weekly_close = d.close.groupby(wk).last().shift(1)          # last COMPLETED week
    wtrend = weekly_close > weekly_close.rolling(int(trend)).mean()
    up_trend = wtrend.reindex(wk).set_axis(idx)
    dow = pd.Series(idx.dayofweek, index=idx)
    entry = (dow == day).values[:, None] & (d.close < wk_open) & up_trend
    # hold from the entry close until the last trading day of the week
    from .indicators import next_trading_day
    last_day = pd.Series(next_trading_day(idx).to_period("W") != wk, index=idx)
    out = pd.DataFrame(0.0, index=idx, columns=d.close.columns)
    for s in d.close.columns:
        e = entry[s].fillna(False).values
        pos = np.zeros(len(idx))
        held = False
        for i in range(len(idx)):
            if held and last_day.iloc[i]:
                held = False
            elif e[i]:
                held = True
            pos[i] = 1.0 if held else 0.0
        out[s] = pos
    return out / max(out.shape[1], 1)


# ---------------------------------------------------------------- composite volume profile on daily bars
@family
def volume_profile(d, n=60, mode="val_bounce", bins=30, value=0.7, max_hold=20, trend=200, short=False, reset=None):
    """Composite / fixed-range volume profile of the past n bars (each bar's volume spread over its range),
    rebuilt every bar from past bars only. val_bounce: in an uptrend buy a bullish bar at the value-area low,
    target the POC; poc_reclaim: buy a close back above the POC after being below it; vah_break: buy a close
    above the value-area high (acceptance above value), exit back inside; lvn_break: buy a close above a
    low-volume node (a bin with < 30% of the average volume) sitting above the POC."""
    from .intraday_rules_extra import _value_area
    n = max(10, int(n))
    c, h, l, o, v = d.close, d.high, d.low, d.open, d.volume
    N = len(c)
    rs = _reset_arr(reset, N)
    tr = _trend_ok(d, trend)

    def one(s):
        hh, ll, cc, oo, vv = h[s].values, l[s].values, c[s].values, o[s].values, v[s].values
        ok = tr[s].values
        val, poc, vah = np.full(N, NAN), np.full(N, NAN), np.full(N, NAN)
        lvn = np.full(N, NAN)
        for t in range(n, N):
            a_, p_, b_ = _value_area(ll[t - n:t], hh[t - n:t], vv[t - n:t], bins, value)
            val[t], poc[t], vah[t] = a_, p_, b_
            if mode == "lvn_break" and not np.isnan(p_):
                top, bot = np.nanmax(hh[t - n:t]), np.nanmin(ll[t - n:t])
                edges = np.linspace(bot, top, bins + 1)
                prof = np.zeros(bins)
                for x, y, w in zip(ll[t - n:t], hh[t - n:t], vv[t - n:t]):
                    i0 = max(min(int(np.searchsorted(edges, x, "right") - 1), bins - 1), 0)
                    i1 = max(min(int(np.searchsorted(edges, y, "right") - 1), bins - 1), 0)
                    prof[i0:i1 + 1] += w / (i1 - i0 + 1)
                thin = np.flatnonzero((prof < 0.3 * prof.mean()) & ((edges[:-1] + edges[1:]) / 2 > p_))
                if len(thin):
                    lvn[t] = (edges[thin[0]] + edges[thin[0] + 1]) / 2
        z = np.full(N, NAN)
        if mode == "val_bounce":
            el = (ll <= val) & (cc > val) & (cc > oo) & ok
            es = (hh >= vah) & (cc < vah) & (cc < oo) & ~ok
            return _sim(cc, el, val - (vah - val) * 0.2, poc, es if short else None, vah + (vah - val) * 0.2, poc,
                        int(max_hold), reset=rs)
        if mode == "poc_reclaim":
            prev_c = np.r_[NAN, cc[:-1]]
            prev_p = np.r_[NAN, poc[:-1]]
            el = (prev_c < prev_p) & (cc > poc) & ok
            es = (prev_c > prev_p) & (cc < poc) & ~ok
            return _sim(cc, el, val, vah, es if short else None, vah, val, int(max_hold), reset=rs)
        if mode == "vah_break":
            el = (cc > vah) & ok
            es = (cc < val) & ~ok
            return _sim(cc, el, z, z, es if short else None, z, z, int(max_hold), exit_l=cc < poc, exit_s=cc > poc,
                        reset=rs)
        el = (cc > lvn) & (np.r_[NAN, cc[:-1]] <= np.r_[NAN, lvn[:-1]]) & ok
        return _sim(cc, el, poc, z, None, z, z, int(max_hold), reset=rs)
    return _assemble(d, one)


# ---------------------------------------------------------------- volatility risk premium (377-380)
@family
def vrp_switch(d, vix="^VIX", on="SPY", n=20, threshold=0.0, risk_on=("SPY",), risk_off=("IEF",)):
    """Volatility risk premium timing: implied volatility (VIX) above the market's realized volatility over the
    last n days means option sellers are being paid and markets tend to be calm - be risk-on; when realized vol
    exceeds implied (VRP < threshold), switch to the risk-off asset. (Bollerslev, Tauchen & Zhou, 'Expected Stock
    Returns and Variance Risk Premia', RFS 2009.)"""
    cols = d.close.columns
    out = pd.DataFrame(0.0, index=d.close.index, columns=cols)
    if vix not in cols or on not in cols:
        return out
    rv = d.close[on].pct_change().rolling(int(n)).std() * np.sqrt(252) * 100
    vrp = d.close[vix] - rv
    good = (vrp > threshold) & vrp.notna()
    ron = [x for x in risk_on if x in cols]
    roff = [x for x in risk_off if x in cols]
    for x in ron:
        out.loc[good, x] = 1.0 / max(len(ron), 1)
    for x in roff:
        out.loc[~good & vrp.notna(), x] = 1.0 / max(len(roff), 1)
    return out
