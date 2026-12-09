"""More intraday rules (2026-12-09, Jaylen's 50 strategy categories), registered into intraday_rules.RULES.

Two groups:
1. "pa_<name>": every price-action / smart-money / indicator rule from autotrader/price_action.py run on
   intraday bars. Open trades start flat each session (the engine also forces flat at the close); zones,
   swing points and levels from earlier bars - yesterday included - stay valid, as a chart reader uses them.
2. Session rules that only exist intraday: ICT Silver Bullet, Judas swing, Power of Three (AMD), previous
   day high/low, Larry Williams volatility breakout, VWAP standard-deviation bands, and Market/Volume
   Profile value-area rules (Dalton's 80% rule and open-outside acceptance).

Times are New York bar END times in minutes after midnight (10:00 = 600, 11:00 = 660, close = 960).
Every signal uses bars up to and including the current one; the engine fills at the next bar's open.
Entries happen at most once per session per direction unless a rule says otherwise.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import intraday
from .families import FAMILIES
from .price_action import NAN, PA_RULES, _sim
from .strategy import MarketData


def _ctx(data: MarketData):
    idx = data.close.index
    tod = intraday.minute_of_day(idx).values
    d = np.diff(tod)
    step = int(d[d > 0].min()) if (d > 0).any() else 30
    end = np.minimum(tod + step, 960)
    first = intraday.first_bar_mask(idx)
    day_id = np.cumsum(first) - 1
    return idx, end, first, day_id


def _daily_hl(data: MarketData, sym: str, day_id: np.ndarray):
    """Previous session's high and low on every bar of today."""
    h = pd.Series(data.high[sym].values).groupby(day_id).max()
    l = pd.Series(data.low[sym].values).groupby(day_id).min()
    return h.shift(1).values[day_id], l.shift(1).values[day_id]


def _one_per_day(mask: np.ndarray, day_id: np.ndarray) -> np.ndarray:
    """Keep only the first True of each session."""
    s = pd.Series(mask.astype(int))
    c = s.groupby(day_id).cumsum().values
    return mask & (c == 1)


def _per_symbol(data: MarketData, fn) -> pd.DataFrame:
    out = pd.DataFrame(0.0, index=data.close.index, columns=data.close.columns)
    for s in data.close.columns:
        out[s] = fn(s)
    return out / max(out.shape[1], 1)


# ---------------------------------------------------------------- ICT session models
def silver_bullet(data: MarketData, p: dict) -> pd.DataFrame:
    """ICT Silver Bullet: inside the 10:00-11:00 window, the first fair value gap (low[t] > high[t-2] for
    longs) that forms AFTER price has swept liquidity on the other side - the low of the 9:30-10:00 range
    (sweep="open_range") or yesterday's low (sweep="prev_day") - is entered at the close of the gap bar.
    Stop on a close beyond the first candle of the gap, target rr x risk, otherwise out at the close.
    Pre-market (Asian/London) ranges are not in regular-hours data, so the opening range stands in."""
    ws, we, rr = p.get("window_start", 600), p.get("window_end", 660), p.get("rr", 2.0)
    sweep = p.get("sweep", "open_range")
    idx, end, first, day_id = _ctx(data)

    def one(s):
        o, h, l, c = (getattr(data, f)[s].values for f in ("open", "high", "low", "close"))
        pdh, pdl = _daily_hl(data, s, day_id)
        n = len(c)
        el, es = np.zeros(n, bool), np.zeros(n, bool)
        sl, tl, ss, ts = (np.full(n, NAN) for _ in range(4))
        orh = orl = NAN
        swept_lo = swept_hi = done_l = done_s = False
        for i in range(n):
            if first[i]:
                orh, orl = -np.inf, np.inf
                swept_lo = swept_hi = done_l = done_s = False
            if end[i] <= ws:
                orh, orl = max(orh, h[i]), min(orl, l[i])
                if sweep == "prev_day":
                    swept_lo |= l[i] < pdl[i]
                    swept_hi |= h[i] > pdh[i]
                continue
            ref_lo, ref_hi = (orl, orh) if sweep == "open_range" else (pdl[i], pdh[i])
            in_win = end[i] <= we
            same_day = i >= 2 and day_id[i - 2] == day_id[i]
            if in_win and same_day:
                if swept_lo and not done_l and l[i] > h[i - 2]:
                    el[i], sl[i], done_l = True, l[i - 2], True
                    tl[i] = c[i] + rr * max(c[i] - l[i - 2], 1e-9)
                if swept_hi and not done_s and h[i] < l[i - 2]:
                    es[i], ss[i], done_s = True, h[i - 2], True
                    ts[i] = c[i] - rr * max(h[i - 2] - c[i], 1e-9)
            if in_win:          # the sweep has to come before the gap
                swept_lo |= l[i] < ref_lo
                swept_hi |= h[i] > ref_hi
        return _sim(c, el, sl, tl, es if p.get("short", True) else None, ss, ts, 0, reset=first)
    return _per_symbol(data, one)


def judas_swing(data: MarketData, p: dict) -> pd.DataFrame:
    """ICT Judas swing: a false move in the first `window` minutes. If the early move from the open went
    mostly UP (by at least min_move) and price then closes back below the open before entry_end, sell;
    stop on a close above the early high; out at the close. Mirror for a false early drop."""
    win, mm, ee = p.get("window", 30), p.get("min_move", 0.002), p.get("entry_end", 690)
    idx, end, first, day_id = _ctx(data)
    op = intraday.session_open(data)

    def one(s):
        h, l, c, o = data.high[s].values, data.low[s].values, data.close[s].values, op[s].values
        n = len(c)
        el, es = np.zeros(n, bool), np.zeros(n, bool)
        sl, ss = np.full(n, NAN), np.full(n, NAN)
        z = np.full(n, NAN)
        eh = elo = NAN
        done = False
        for i in range(n):
            if first[i]:
                eh, elo, done = -np.inf, np.inf, False
            if end[i] <= 570 + win:
                eh, elo = max(eh, h[i]), min(elo, l[i])
                continue
            if done or end[i] > ee:
                continue
            up, dn = eh / o[i] - 1, 1 - elo / o[i]
            if up >= mm and up > dn and c[i] < o[i]:
                es[i], ss[i], done = True, eh, True
            elif dn >= mm and dn > up and c[i] > o[i]:
                el[i], sl[i], done = True, elo, True
        return _sim(c, el, sl, z, es if p.get("short", True) else None, ss, z, 0, reset=first)
    return _per_symbol(data, one)


def power_of_three(data: MarketData, p: dict) -> pd.DataFrame:
    """ICT Power of Three (accumulation, manipulation, distribution): the first `range_minutes` build the
    range (accumulation). A later push below the range low (manipulation) followed by a close back inside
    it before entry_end is bought for the move to the other side (distribution): stop on a close below the
    manipulation low, target the range high + rr x range (rr=0: hold to the close). Mirror for shorts."""
    rm, ee, rr = p.get("range_minutes", 60), p.get("entry_end", 780), p.get("rr", 0.0)
    idx, end, first, day_id = _ctx(data)

    def one(s):
        h, l, c = data.high[s].values, data.low[s].values, data.close[s].values
        n = len(c)
        el, es = np.zeros(n, bool), np.zeros(n, bool)
        sl, tl, ss, ts = (np.full(n, NAN) for _ in range(4))
        rh = rl = mlo = mhi = NAN
        done = False
        for i in range(n):
            if first[i]:
                rh, rl, mlo, mhi, done = -np.inf, np.inf, np.inf, -np.inf, False
            if end[i] <= 570 + rm:
                rh, rl = max(rh, h[i]), min(rl, l[i])
                continue
            mlo, mhi = min(mlo, l[i]), max(mhi, h[i])
            if done or end[i] > ee:
                continue
            width = rh - rl
            if mlo < rl and rl < c[i] < rh:
                el[i], sl[i], done = True, mlo, True
                tl[i] = rh + rr * width if rr else NAN
            elif mhi > rh and rl < c[i] < rh:
                es[i], ss[i], done = True, mhi, True
                ts[i] = rl - rr * width if rr else NAN
        return _sim(c, el, sl, tl, es if p.get("short", True) else None, ss, ts, 0, reset=first)
    return _per_symbol(data, one)


def pdhl(data: MarketData, p: dict) -> pd.DataFrame:
    """Previous day high/low. mode "breakout": buy the first close above yesterday's high (stop on a close
    back below it), sell the first close below yesterday's low; out at the close. mode "sweep": the
    liquidity-grab version - a bar that trades above yesterday's high but closes back below it is sold
    (stop on a close above the day's high so far), and the mirror at yesterday's low is bought."""
    mode = p.get("mode", "breakout")
    idx, end, first, day_id = _ctx(data)

    def one(s):
        h, l, c = data.high[s].values, data.low[s].values, data.close[s].values
        pdh, pdl = _daily_hl(data, s, day_id)
        dh = pd.Series(h).groupby(day_id).cummax().values
        dl = pd.Series(l).groupby(day_id).cummin().values
        n = len(c)
        z = np.full(n, NAN)
        if mode == "breakout":
            el, es = _one_per_day(c > pdh, day_id), _one_per_day(c < pdl, day_id)
            sl, ss = pdh, pdl
        else:
            el, es = _one_per_day((l < pdl) & (c > pdl), day_id), _one_per_day((h > pdh) & (c < pdh), day_id)
            sl, ss = dl, dh
        return _sim(c, el, sl, z, es if p.get("short", True) else None, ss, z, 0, reset=first)
    return _per_symbol(data, one)


def vol_breakout(data: MarketData, p: dict) -> pd.DataFrame:
    """Larry Williams volatility breakout ('Long-Term Secrets to Short-Term Trading', 1999): buy the first
    close above today's open + k x yesterday's range, sell the first close below open - k x range; stop on a
    close back through the open; out at the close."""
    k = p.get("k", 0.5)
    idx, end, first, day_id = _ctx(data)
    op = intraday.session_open(data)

    def one(s):
        c, o = data.close[s].values, op[s].values
        pdh, pdl = _daily_hl(data, s, day_id)
        rng = pdh - pdl
        n = len(c)
        z = np.full(n, NAN)
        el = _one_per_day(c > o + k * rng, day_id)
        es = _one_per_day(c < o - k * rng, day_id)
        return _sim(c, el, o, z, es if p.get("short", True) else None, o, z, 0, reset=first)
    return _per_symbol(data, one)


def vwap_bands(data: MarketData, p: dict) -> pd.DataFrame:
    """VWAP standard-deviation bands (volume-weighted spread of price around session VWAP). mode "revert":
    buy a close below VWAP - k sd and sell it back at VWAP (shorts mirror above the upper band). mode
    "break": buy a close above VWAP + k sd and hold while price stays above VWAP (shorts mirror)."""
    k, skip, mode = p.get("k", 2.0), p.get("skip_first_bars", 3), p.get("mode", "revert")
    idx, end, first, day_id = _ctx(data)
    tp = (data.high + data.low + data.close) / 3
    v = data.volume.fillna(0)
    num, num2, den = (tp * v).groupby(day_id).cumsum(), (tp * tp * v).groupby(day_id).cumsum(), v.groupby(day_id).cumsum()
    vw = (num / den.replace(0, np.nan))
    sd = np.sqrt((num2 / den.replace(0, np.nan) - vw ** 2).clip(lower=0))
    k_in_day = pd.Series(1, index=idx).groupby(day_id).cumcount().values
    ok = k_in_day >= skip

    def one(s):
        c, w, d = data.close[s].values, vw[s].values, sd[s].values
        n = len(c)
        z = np.full(n, NAN)
        if mode == "revert":
            el, es = ok & (c < w - k * d), ok & (c > w + k * d)
            return _sim(c, el, z, w, es if p.get("short", True) else None, z, w, 0, reset=first)
        el, es = ok & (c > w + k * d), ok & (c < w - k * d)
        return _sim(c, el, w, z, es if p.get("short", True) else None, w, z, 0, reset=first)
    return _per_symbol(data, one)


def _value_area(lo, hi, weight, bins, value):
    """Value area (VAL, POC, VAH) of one session from its bars: each bar's weight (volume, or 1 for a
    time-price-opportunity count) is spread evenly over the price bins its range covers; the value area
    grows from the busiest bin toward the busier neighbour until it holds `value` of the total."""
    top, bot = np.nanmax(hi), np.nanmin(lo)
    if not np.isfinite(top) or not np.isfinite(bot) or top <= bot:
        return NAN, NAN, NAN
    edges = np.linspace(bot, top, bins + 1)
    prof = np.zeros(bins)
    for a, b, w in zip(lo, hi, weight):
        if np.isnan(a) or np.isnan(b) or np.isnan(w):
            continue
        i0 = min(int(np.searchsorted(edges, a, "right") - 1), bins - 1)
        i1 = min(int(np.searchsorted(edges, b, "right") - 1), bins - 1)
        i0, i1 = max(i0, 0), max(i1, 0)
        prof[i0:i1 + 1] += w / (i1 - i0 + 1)
    tot = prof.sum()
    if tot <= 0:
        return NAN, NAN, NAN
    poc = int(prof.argmax())
    a = b = poc
    acc = prof[poc]
    while acc < value * tot and (a > 0 or b < bins - 1):
        up = prof[b + 1] if b < bins - 1 else -1
        dn = prof[a - 1] if a > 0 else -1
        if up >= dn:
            b += 1
            acc += up
        else:
            a -= 1
            acc += dn
    return edges[a], (edges[poc] + edges[poc + 1]) / 2, edges[b + 1]


def value_area(data: MarketData, p: dict) -> pd.DataFrame:
    """Market Profile (kind="tpo": time at price) or Volume Profile (kind="volume": volume at price) of the
    PREVIOUS session gives its value area (70% by default) and point of control.
    mode "80pct" (Dalton's 80% rule): after opening outside yesterday's value area, `confirm_bars` straight
    closes back inside it are traded toward the far side of the value area (target), stop on a close back
    outside. mode "acceptance": after opening outside, if the first `confirm_bars` closes all stay outside,
    trade away from value (stop on a close back inside); out at the close."""
    kind, mode = p.get("kind", "tpo"), p.get("mode", "80pct")
    bins, value, cb = int(p.get("bins", 40)), p.get("value", 0.7), max(1, int(p.get("confirm_bars", 2)))
    idx, end, first, day_id = _ctx(data)
    ndays = int(day_id.max()) + 1 if len(day_id) else 0

    def one(s):
        h, l, c, o, v = (getattr(data, f)[s].values for f in ("high", "low", "close", "open", "volume"))
        starts = np.flatnonzero(first)
        bounds = list(starts) + [len(c)]
        va = np.full((ndays, 3), NAN)
        for dd in range(ndays):
            a, b = bounds[dd], bounds[dd + 1]
            w = np.ones(b - a) if kind == "tpo" else v[a:b]
            va[dd] = _value_area(l[a:b], h[a:b], w, bins, value)
        prev = np.vstack([np.full((1, 3), NAN), va[:-1]])[day_id] if ndays else np.full((len(c), 3), NAN)
        val, vah = prev[:, 0], prev[:, 2]
        day_open = o[np.asarray(starts)[day_id]] if ndays else o
        n = len(c)
        el, es = np.zeros(n, bool), np.zeros(n, bool)
        sl, tl, ss, ts = (np.full(n, NAN) for _ in range(4))
        run, done, bar_no = 0, False, 0
        for i in range(n):
            if first[i]:
                run, done, bar_no = 0, False, 0
            bar_no += 1
            if done or np.isnan(vah[i]):
                continue
            above, below = day_open[i] > vah[i], day_open[i] < val[i]
            if not (above or below):
                continue
            inside = val[i] < c[i] < vah[i]
            if mode == "80pct":
                run = run + 1 if inside else 0
                if run >= cb:
                    done = True
                    if above:
                        es[i], ss[i], ts[i] = True, vah[i], val[i]
                    else:
                        el[i], sl[i], tl[i] = True, val[i], vah[i]
            else:
                outside = c[i] > vah[i] if above else c[i] < val[i]
                if not outside:
                    done = True          # came back inside early: no acceptance today
                    continue
                if bar_no >= cb:
                    done = True
                    if above:
                        el[i], sl[i] = True, vah[i]
                    else:
                        es[i], ss[i] = True, val[i]
        return _sim(c, el, sl, tl, es if p.get("short", True) else None, ss, ts, 0, reset=first)
    return _per_symbol(data, one)


# ---------------------------------------------------------------- more session rules (second list, 161-200)
def ib_breakout(data: MarketData, p: dict) -> pd.DataFrame:
    """Initial balance (Market Profile: the first `ib_minutes`, default 60). Buy the first close above the IB
    high (sell below the IB low) before entry_end; stop at the IB middle; target the IB high + ext x IB range
    (ext=0: hold to the close). mode="fade": trade a failed IB break back into the range instead."""
    ibm, ee, ext, mode = p.get("ib_minutes", 60), p.get("entry_end", 900), p.get("ext", 1.0), p.get("mode", "break")
    idx, end, first, day_id = _ctx(data)

    def one(s):
        h, l, c = data.high[s].values, data.low[s].values, data.close[s].values
        n = len(c)
        el, es = np.zeros(n, bool), np.zeros(n, bool)
        sl, tl, ss, ts = (np.full(n, NAN) for _ in range(4))
        ih = il = NAN
        done = brk_u = brk_d = False
        for i in range(n):
            if first[i]:
                ih, il, done, brk_u, brk_d = -np.inf, np.inf, False, False, False
            if end[i] <= 570 + ibm:
                ih, il = max(ih, h[i]), min(il, l[i])
                continue
            if done or end[i] > ee:
                continue
            mid, rng = (ih + il) / 2, ih - il
            if mode == "break":
                if c[i] > ih:
                    el[i], sl[i], tl[i], done = True, mid, (ih + ext * rng) if ext else NAN, True
                elif c[i] < il:
                    es[i], ss[i], ts[i], done = True, mid, (il - ext * rng) if ext else NAN, True
            else:
                brk_u |= h[i] > ih
                brk_d |= l[i] < il
                if brk_u and c[i] < ih and c[i] > mid:
                    es[i], ss[i], ts[i], done = True, ih + 0.5 * rng, il, True
                elif brk_d and c[i] > il and c[i] < mid:
                    el[i], sl[i], tl[i], done = True, il - 0.5 * rng, ih, True
        return _sim(c, el, sl, tl, es if p.get("short", True) else None, ss, ts, 0, reset=first)
    return _per_symbol(data, one)


def opening_drive(data: MarketData, p: dict) -> pd.DataFrame:
    """Opening drive (Dalton): if the first `minutes` move from the open by at least min_move and close in the
    top (bottom) fifth of their range, trade with it to the close; stop on a close back through the open."""
    mins, mm = p.get("minutes", 30), p.get("min_move", 0.003)
    idx, end, first, day_id = _ctx(data)
    op = intraday.session_open(data)

    def one(s):
        h, l, c, o = data.high[s].values, data.low[s].values, data.close[s].values, op[s].values
        n = len(c)
        el, es = np.zeros(n, bool), np.zeros(n, bool)
        z = np.full(n, NAN)
        hi = lo = NAN
        for i in range(n):
            if first[i]:
                hi, lo = -np.inf, np.inf
            if end[i] <= 570 + mins:
                hi, lo = max(hi, h[i]), min(lo, l[i])
                if end[i] == 570 + mins or (i + 1 < n and end[i + 1] > 570 + mins and not first[i + 1]):
                    rng = hi - lo
                    if rng > 0:
                        if c[i] / o[i] - 1 >= mm and c[i] >= hi - 0.2 * rng:
                            el[i] = True
                        elif 1 - c[i] / o[i] >= mm and c[i] <= lo + 0.2 * rng:
                            es[i] = True
        return _sim(c, el, o, z, es if p.get("short", True) else None, o, z, 0, reset=first)
    return _per_symbol(data, one)


def gap_and_go(data: MarketData, p: dict) -> pd.DataFrame:
    """Gap and go: after an opening gap of at least min_gap, if the first bar closes in the gap's direction,
    trade with the gap to the close; stop on a close beyond the first bar's far end."""
    g = p.get("min_gap", 0.005)
    idx, end, first, day_id = _ctx(data)
    pc = intraday.prev_session_close(data)

    def one(s):
        o, h, l, c = (getattr(data, f)[s].values for f in ("open", "high", "low", "close"))
        prev = pc[s].values
        gap = o / prev - 1
        el = first & (gap >= g) & (c > o)
        es = first & (gap <= -g) & (c < o)
        z = np.full(len(c), NAN)
        return _sim(c, el, l, z, es if p.get("short", True) else None, h, z, 0, reset=first)
    return _per_symbol(data, one)


def hod_breakout(data: MarketData, p: dict) -> pd.DataFrame:
    """Session high/low breakout: after `after` (bar end, default 11:00) buy the first close above the day's
    high so far (sell below its low); stop on a close back below the old high; out at the close."""
    after = p.get("after", 660)
    idx, end, first, day_id = _ctx(data)

    def one(s):
        h, l, c = data.high[s].values, data.low[s].values, data.close[s].values
        prev_hi = pd.Series(h).groupby(day_id).cummax().groupby(day_id).shift(1).values
        prev_lo = pd.Series(l).groupby(day_id).cummin().groupby(day_id).shift(1).values
        el = _one_per_day((end > after) & (c > prev_hi), day_id)
        es = _one_per_day((end > after) & (c < prev_lo), day_id)
        z = np.full(len(c), NAN)
        return _sim(c, el, prev_hi, z, es if p.get("short", True) else None, prev_lo, z, 0, reset=first)
    return _per_symbol(data, one)


def dev_poc(data: MarketData, p: dict) -> pd.DataFrame:
    """Developing point of control: from `after` on, long while price is above today's developing volume POC
    and that POC is higher than `lag` bars ago (value migrating up); short in the mirror case."""
    after, lag, bins = p.get("after", 630), int(p.get("lag", 6)), int(p.get("bins", 40))
    idx, end, first, day_id = _ctx(data)

    def one(s):
        h, l, c, v = (getattr(data, f)[s].values for f in ("high", "low", "close", "volume"))
        n = len(c)
        poc = np.full(n, NAN)
        start = 0
        for i in range(n):
            if first[i]:
                start = i
            if end[i] < after - 60:
                continue
            _, pc_, _ = _value_area(l[start:i + 1], h[start:i + 1], v[start:i + 1], bins, 0.7)
            poc[i] = pc_
        prev = pd.Series(poc).groupby(day_id).shift(lag).values
        w = np.where((end >= after) & (c > poc) & (poc > prev), 1.0, 0.0)
        if p.get("short", True):
            w = np.where((end >= after) & (c < poc) & (poc < prev), -1.0, w)
        return w
    return _per_symbol(data, one)


_EXTRA_RULES = dict({"ib_breakout": ib_breakout, "opening_drive": opening_drive, "gap_and_go": gap_and_go,
                      "hod_breakout": hod_breakout, "dev_poc": dev_poc})
_EXTRA_INFO = dict({
    "ib_breakout": ("Initial balance: trade a break of the first hour's range (or fade a failed break), flat at the close.",
                    "Dalton, Jones & Dalton, 'Mind Over Markets' (initial balance and range extension)",
                    "https://www.marketcalls.in/market-profile/market-profile-how-to-play-80-percentage-rule.html"),
    "opening_drive": ("Opening drive: a strong one-way first half hour closing near its extreme is followed to the close.",
                      "Dalton, 'Mind Over Markets' (open types: open-drive)", ""),
    "gap_and_go": ("Gap and go: an opening gap whose first bar closes in the gap direction is traded with the gap to the close.",
                   "Caporale & Plastun, 'Price gaps: Another market anomaly?' (2017); day-trading gap-and-go practice",
                   "https://doi.org/10.1080/10293523.2017.1333563"),
    "hod_breakout": ("Session high/low breakout after 11:00: buy a new high of day, sell a new low, flat at the close.",
                     "Crabel (1990); Zarattini & Aziz intraday momentum work", ""),
    "dev_poc": ("Developing POC: stay with price while it holds above a rising developing volume point of control.",
                "Steidlmayer Market Profile; Dalton, 'Markets in Profile' (2007)", ""),
})


# ---------------------------------------------------------------- price-action rules on intraday bars
def _pa_rule(name):
    fam = FAMILIES[name]

    def rule(data: MarketData, p: dict) -> pd.DataFrame:
        p = dict(p or {})
        bias = p.pop("bias", None)
        reset = intraday.first_bar_mask(data.close.index)
        w = fam(data, reset=reset, **p).reindex(columns=data.close.columns).fillna(0.0)
        if bias == "daily":
            # ICT daily bias: yesterday closed above the day before's high -> longs only; below its low -> shorts only
            idx, end, first, day_id = _ctx(data)
            for s in w.columns:
                dc = pd.Series(data.close[s].values).groupby(day_id).last()
                dh = pd.Series(data.high[s].values).groupby(day_id).max()
                dl = pd.Series(data.low[s].values).groupby(day_id).min()
                bull = (dc.shift(1) > dh.shift(2)).values[day_id]
                bear = (dc.shift(1) < dl.shift(2)).values[day_id]
                v = w[s].values
                w[s] = np.where(v > 0, v * bull, np.where(v < 0, v * bear, 0.0))
        return w
    rule.__name__ = f"pa_{name}"
    rule.__doc__ = fam.__doc__
    return rule


PA_INTRADAY = {f"pa_{n}": _pa_rule(n) for n in PA_RULES}

SESSION_RULES = {"silver_bullet": silver_bullet, "judas_swing": judas_swing, "power_of_three": power_of_three,
                 "pdhl": pdhl, "vol_breakout": vol_breakout, "vwap_bands": vwap_bands, "value_area": value_area}

ICT = ("ICT (Michael Huddleston) public mentorship material; mechanical definitions after LuxAlgo's concept library",
       "https://www.luxalgo.com/library/concept/unicorn/")
SESSION_INFO = {
    "silver_bullet": ("ICT Silver Bullet: first fair value gap in the 10:00-11:00 window after a liquidity sweep of the "
                      "opening range (or yesterday's low/high), stop behind the gap's first candle, 2R target, flat at the close.",
                      "ICT Silver Bullet (Huddleston); rules as tested in Trader's Second Brain 'first FVG after 10am' "
                      "(MNQ, 3 years: 1,566 trades, PF 1.16)",
                      "https://traderssecondbrain.com/strategies/ict-silver-bullet-first-fvg-after-10am"),
    "judas_swing": ("ICT Judas swing: fade a false early move - when the first half hour's push from the open reverses "
                    "through the open, trade the reversal to the close, stop beyond the early extreme.", *ICT),
    "power_of_three": ("ICT Power of Three (AMD): opening range = accumulation, a push beyond it = manipulation, a close "
                       "back inside = entry toward the other side (distribution), flat at the close.", *ICT),
    "pdhl": ("Previous day high/low: trade breakouts of (or sweeps and reclaims around) yesterday's extremes, flat at the close.",
             "Osler, 'Support for Resistance: Technical Analysis and Intraday Exchange Rates', FRBNY Economic Policy "
             "Review 2000 (orders cluster at prior highs/lows)",
             "https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf"),
    "vol_breakout": ("Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below "
                     "open - k x range), stop at the open, flat at the close.",
                     "Williams, 'Long-Term Secrets to Short-Term Trading' (1999); Crabel, 'Day Trading with Short Term "
                     "Price Patterns and Opening Range Breakout' (1990)", "https://www.luxalgo.com/library/concept/volatility-breakout/"),
    "vwap_bands": ("VWAP standard-deviation bands: revert from 2-sd extremes back to VWAP, or ride closes beyond the bands "
                   "while price holds VWAP; flat at the close.",
                   "Berkowitz, Logue & Noser, 'The Total Cost of Transactions on the NYSE' (J. Finance 1988, VWAP "
                   "benchmark); Zarattini & Aziz (2023) VWAP trend",
                   "https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/"),
    "value_area": ("Market/Volume Profile value area: after an open outside yesterday's 70% value area, Dalton's 80% rule "
                   "trades back through value once price is accepted inside; the acceptance variant trades away from value.",
                   "Dalton, Jones & Dalton, 'Mind Over Markets' (1990/2013); Steidlmayer Market Profile (CBOT 1984)",
                   "https://www.marketcalls.in/market-profile/market-profile-how-to-play-80-percentage-rule.html"),
}


SESSION_RULES.update(_EXTRA_RULES)
SESSION_INFO.update(_EXTRA_INFO)


def register(rules: dict, info: dict) -> None:
    rules.update(SESSION_RULES)
    rules.update(PA_INTRADAY)
    info.update(SESSION_INFO)
    from .price_action_sources import SOURCES
    for n in PA_RULES:
        desc, src, url = SOURCES.get(n) or ((PA_INTRADAY[f"pa_{n}"].__doc__ or n).strip().split("\n")[0], "see docstring", "")
        info[f"pa_{n}"] = (desc + " (intraday bars, flat at the close)", src, url)
