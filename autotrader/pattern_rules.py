"""Chart patterns, Fibonacci, Elliott wave, harmonic patterns and bar breakouts (categories 51-80 and
161-200 of Jaylen's list, 2026-12-09).

Patterns are read from the sequence of confirmed, alternating swing points (k-bar fractals; a swing is only
known k bars after it happens), following Lo, Mamaysky & Wang, 'Foundations of Technical Analysis'
(J. Finance 2000), who defined head-and-shoulders, broadening, triangle, rectangle and double top/bottom
patterns on five consecutive extrema. Each new swing point re-checks the detectors; a found pattern is
'armed' with a trigger level (e.g. the neckline), a stop and a target, and it is traded only when a later
close breaks the trigger, before the pattern expires or is invalidated. Harmonic patterns (Carney, 'Harmonic
Trading' 2010) are traded in their potential reversal zone (PRZ), computed from X-A-B-C before D happens.

All weights use bars up to t only; positions are split equally across symbols.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .families import _atr, _trend_ok
from .price_action import NAN, _assemble, _reset_arr, _sim, pa
from .strategy import MarketData


# ---------------------------------------------------------------- swing sequence
def pivot_events(h: np.ndarray, l: np.ndarray, k: int):
    """Confirmed swing points in the order they become known: list of (confirm_bar, type, price, pivot_bar),
    type +1 = high, -1 = low. Bar p is a swing high if high[p] > the k highs before it and >= the k after it,
    known at bar p+k (same rule as price_action.swings)."""
    H, L = pd.Series(h, dtype=float), pd.Series(l, dtype=float)
    ph, pl = H.shift(k), L.shift(k)
    fh = (ph > H.rolling(k).max().shift(k + 1)) & (ph >= H.rolling(k).max())
    fl = (pl < L.rolling(k).min().shift(k + 1)) & (pl <= L.rolling(k).min())
    ev = [(int(t), 1, float(ph.iloc[t]), int(t) - k) for t in np.flatnonzero(fh.values)]
    ev += [(int(t), -1, float(pl.iloc[t]), int(t) - k) for t in np.flatnonzero(fl.values)]
    ev.sort(key=lambda e: (e[0], e[3]))
    return ev


def _pattern_engine(d: MarketData, detect, k=5, expiry=40, max_hold=40, short=False, reset=None, need=5):
    """Drive `detect(seq, atr_now) -> list of (dir, trigger, stop, target)` at each new swing point and trade
    the trigger breaks. seq is a list of (type, price, pivot_bar), alternating, most recent last."""
    a_all = _atr(d, 14).shift(1)
    N = len(d.close)
    rs = _reset_arr(reset, N)

    def one(s):
        h, l, c = d.high[s].values, d.low[s].values, d.close[s].values
        a = a_all[s].values
        ev = pivot_events(h, l, max(1, int(k)))
        el, es = np.zeros(N, bool), np.zeros(N, bool)
        sl, tl, ss, ts = (np.full(N, NAN) for _ in range(4))
        seq = []
        armed = []          # (dir, trigger, stop, target, born)
        j = 0
        for t in range(N):
            changed = False
            while j < len(ev) and ev[j][0] == t:
                _, typ, price, p = ev[j]
                if seq and seq[-1][0] == typ:
                    if (typ == 1 and price > seq[-1][1]) or (typ == -1 and price < seq[-1][1]):
                        seq[-1] = (typ, price, p)
                        changed = True
                else:
                    seq.append((typ, price, p))
                    changed = True
                j += 1
            if changed and len(seq) >= need:
                for pat in detect(seq[-12:], a[t]):
                    armed.append((*pat, t))
            keep = []
            for dr, trig, stop, tgt, born in armed:
                if t - born > expiry:
                    continue
                if dr > 0:
                    if c[t] < stop:
                        continue
                    if c[t] > trig and not el[t]:
                        el[t], sl[t], tl[t] = True, stop, tgt
                        continue
                else:
                    if c[t] > stop:
                        continue
                    if c[t] < trig and not es[t]:
                        es[t], ss[t], ts[t] = True, stop, tgt
                        continue
                keep.append((dr, trig, stop, tgt, born))
            armed = keep[-20:]
        return _sim(c, el, sl, tl, es if short else None, ss, ts, int(max_hold), reset=rs)
    return _assemble(d, one)


def _near(a, b, tol):
    return abs(a - b) <= tol * (abs(a) + abs(b)) / 2


def _types(seq, first):
    """True if the last len(seq) points alternate starting with `first` (+1 high / -1 low)."""
    return seq[0][0] == first


# ---------------------------------------------------------------- classic patterns (Lo-Mamaysky-Wang)
def _detect_classic(pattern, tol, min_sep):
    def det(seq, atr):
        out = []
        P = [x[1] for x in seq]
        I = [x[2] for x in seq]
        T = [x[0] for x in seq]
        if pattern in ("head_shoulders", "inverse_head_shoulders", "triple_top", "triple_bottom", "rectangle",
                       "sym_triangle", "asc_triangle", "desc_triangle", "rising_wedge", "falling_wedge", "broadening"):
            if len(P) < 5:
                return out
            e1, e2, e3, e4, e5 = P[-5:]
            top = T[-5] == 1         # E1 is a high
            if pattern == "head_shoulders" and top and e3 > e1 and e3 > e5 and _near(e1, e5, tol) and _near(e2, e4, tol):
                neck = min(e2, e4)
                out.append((-1, neck, e5, neck - (e3 - neck)))
            if pattern == "inverse_head_shoulders" and not top and e3 < e1 and e3 < e5 and _near(e1, e5, tol) and _near(e2, e4, tol):
                neck = max(e2, e4)
                out.append((1, neck, e5, neck + (neck - e3)))
            if pattern == "triple_top" and top and _near(e1, e3, tol) and _near(e3, e5, tol) and _near(e1, e5, tol):
                neck = min(e2, e4)
                out.append((-1, neck, max(e1, e3, e5), neck - (max(e1, e3, e5) - neck)))
            if pattern == "triple_bottom" and not top and _near(e1, e3, tol) and _near(e3, e5, tol) and _near(e1, e5, tol):
                neck = max(e2, e4)
                out.append((1, neck, min(e1, e3, e5), neck + (neck - min(e1, e3, e5))))
            highs = [e1, e3, e5] if top else [e2, e4]
            lows = [e2, e4] if top else [e1, e3, e5]
            if pattern == "rectangle" and all(_near(x, np.mean(highs), tol / 2) for x in highs) \
                    and all(_near(x, np.mean(lows), tol / 2) for x in lows) and min(highs) > max(lows):
                hgt = max(highs) - min(lows)
                out.append((1, max(highs), min(lows), max(highs) + hgt))
                out.append((-1, min(lows), max(highs), min(lows) - hgt))
            desc_h = all(highs[i] > highs[i + 1] for i in range(len(highs) - 1))
            asc_h = all(highs[i] < highs[i + 1] for i in range(len(highs) - 1))
            asc_l = all(lows[i] < lows[i + 1] for i in range(len(lows) - 1))
            desc_l = all(lows[i] > lows[i + 1] for i in range(len(lows) - 1))
            flat_h = all(_near(x, np.mean(highs), tol) for x in highs)
            flat_l = all(_near(x, np.mean(lows), tol) for x in lows)
            hgt = max(P[-5:]) - min(P[-5:])
            last_h, last_l = highs[-1], lows[-1]
            if pattern == "sym_triangle" and desc_h and asc_l:
                out.append((1, last_h, last_l, last_h + hgt))
                out.append((-1, last_l, last_h, last_l - hgt))
            if pattern == "asc_triangle" and flat_h and asc_l:
                out.append((1, max(highs), last_l, max(highs) + hgt))
            if pattern == "desc_triangle" and flat_l and desc_h:
                out.append((-1, min(lows), last_h, min(lows) - hgt))
            # wedges: both sides move the same way and converge (slopes per bar from the swing bars)
            hi_i = [I[-5 + i] for i in range(5) if T[-5 + i] == 1]
            lo_i = [I[-5 + i] for i in range(5) if T[-5 + i] == -1]
            if len(hi_i) >= 2 and len(lo_i) >= 2:
                sh = (highs[-1] - highs[0]) / max(hi_i[-1] - hi_i[0], 1)
                sl_ = (lows[-1] - lows[0]) / max(lo_i[-1] - lo_i[0], 1)
                if pattern == "rising_wedge" and asc_h and asc_l and sl_ > sh > 0:
                    out.append((-1, last_l, last_h, last_l - hgt))
                if pattern == "falling_wedge" and desc_h and desc_l and sh < sl_ < 0:
                    out.append((1, last_h, last_l, last_h + hgt))
            if pattern == "broadening" and asc_h and desc_l:
                out.append((1, last_h, last_l, last_h + hgt))
                out.append((-1, last_l, last_h, last_l - hgt))
        if pattern in ("double_top", "double_bottom") and len(P) >= 3:
            e1, e2, e3 = P[-3:]
            if pattern == "double_top" and T[-3] == 1 and _near(e1, e3, tol) and I[-1] - I[-3] >= min_sep:
                out.append((-1, e2, max(e1, e3), e2 - (max(e1, e3) - e2)))
            if pattern == "double_bottom" and T[-3] == -1 and _near(e1, e3, tol) and I[-1] - I[-3] >= min_sep:
                out.append((1, e2, min(e1, e3), e2 + (e2 - min(e1, e3))))
        if pattern in ("diamond_top", "diamond_bottom") and len(P) >= 7:
            e = P[-7:]
            top = T[-7] == 1
            # broadening (e1..e4) then contracting (e3..e7)
            if top and e[2] > e[0] and e[3] < e[1] and e[4] < e[2] and e[5] > e[3] and e[6] < e[4]:
                out.append((-1, e[5], e[6], e[5] - (e[2] - e[3])))
            if not top and e[2] < e[0] and e[3] > e[1] and e[4] > e[2] and e[5] < e[3] and e[6] > e[4]:
                out.append((1, e[5], e[6], e[5] + (e[3] - e[2])))
        if pattern in ("cup_handle", "inverse_cup_handle") and len(P) >= 4:
            A, B, C, D_ = P[-4:]
            span = I[-2] - I[-4]
            if pattern == "cup_handle" and T[-4] == 1:
                depth = (A - B) / A
                if 0.12 <= depth <= 0.35 and 0.95 * A <= C <= 1.03 * A and span >= min_sep \
                        and (C - D_) / C <= 0.12 and D_ > (A + B) / 2:
                    out.append((1, C, D_, C + (A - B)))
            if pattern == "inverse_cup_handle" and T[-4] == -1:
                depth = (B - A) / A
                if 0.12 <= depth <= 0.35 and 0.97 * A <= C <= 1.05 * A and span >= min_sep \
                        and (D_ - C) / C <= 0.12 and D_ < (A + B) / 2:
                    out.append((-1, C, D_, C - (B - A)))
        return out
    return det


PATTERNS = ("head_shoulders", "inverse_head_shoulders", "double_top", "double_bottom", "triple_top", "triple_bottom",
            "rectangle", "sym_triangle", "asc_triangle", "desc_triangle", "rising_wedge", "falling_wedge",
            "broadening", "diamond_top", "diamond_bottom", "cup_handle", "inverse_cup_handle")


@pa
def chart_pattern(d, pattern="inverse_head_shoulders", k=5, tol=0.015, min_sep=20, expiry=40, max_hold=40,
                  short=False, reset=None):
    """Classic chart patterns from confirmed swing points (Lo, Mamaysky & Wang 2000 definitions; Bulkowski,
    'Encyclopedia of Chart Patterns' for targets). Bullish patterns buy the close that breaks the trigger
    (neckline, flat top, upper line); bearish ones (head and shoulders, tops, rising wedge, descending
    triangle, diamond top, inverse cup) are traded short only if short=True. Stop at the pattern's far side,
    target = the pattern height projected from the break."""
    need = 7 if pattern.startswith("diamond") else 3 if pattern.startswith("double") else 4 if "cup" in pattern else 5
    return _pattern_engine(d, _detect_classic(pattern, tol, min_sep), k, expiry, max_hold, short, reset, need)


@pa
def flag_pattern(d, kind="flag", pole=4.0, max_len=15, retrace=0.5, max_hold=20, short=False, reset=None):
    """Flags and pennants: a pole (a rise of at least `pole` ATR in at most 10 bars) followed by 3-max_len bars
    that give back at most `retrace` of it. Flag: buy the first close above the consolidation's high.
    Pennant: the consolidation must also contract (its second half has lower highs and higher lows than the
    first). Stop below the consolidation, target = pole height. Bear flags/pennants mirror it for shorts."""
    a_all = _atr(d, 14).shift(1)
    N = len(d.close)
    rs = _reset_arr(reset, N)
    max_len = max(3, int(max_len))

    def scan(h, l, c, a, sign):
        en = np.zeros(N, bool)
        st, tg = np.full(N, NAN), np.full(N, NAN)
        H, L = (h, l) if sign > 0 else (-l, -h)
        C = c * sign
        for t in range(25, N):
            if np.isnan(a[t]):
                continue
            for m in range(3, max_len + 1):          # flag length m bars: t-m .. t-1
                pe = t - m - 1                         # pole end bar
                if pe < 11:
                    break
                top = H[pe]
                base = np.min(L[pe - 10:pe + 1])
                hgt = top - base
                if hgt < pole * a[t]:
                    continue
                fh, fl = H[pe + 1:t], L[pe + 1:t]
                if fh.max() > top or fl.min() < top - retrace * hgt:
                    continue
                if kind == "pennant":
                    half = len(fh) // 2
                    if half < 2 or not (fh[half:].max() < fh[:half].max() and fl[half:].min() > fl[:half].min()):
                        continue
                if C[t] > fh.max():
                    en[t] = True
                    st[t] = fl.min() * sign
                    tg[t] = (C[t] + hgt) * sign
                break
        return en, st, tg

    def one(s):
        h, l, c, a = d.high[s].values, d.low[s].values, d.close[s].values, a_all[s].values
        el, sl, tl = scan(h, l, c, a, 1)
        es, ss, ts = scan(h, l, c, a, -1) if short else (None, None, None)
        return _sim(c, el, sl, tl, es, ss, ts, int(max_hold), reset=rs)
    return _assemble(d, one)


@pa
def rounding(d, n=60, r2=0.8, max_hold=40, short=False, reset=None):
    """Rounding bottom / saucer: a quadratic fitted to the last n closes curves up (a > 0) with its low in the
    middle third of the window and a good fit (R^2 >= r2); buy when the close rises above the window's first
    close (the left rim). Rounding top mirrors it for shorts. Exit when the close falls below the fitted low."""
    n = max(10, int(n))
    x = np.arange(n, dtype=float)
    X = np.vstack([x ** 2, x, np.ones(n)]).T
    P = np.linalg.pinv(X)                      # (3, n) least-squares projector
    N = len(d.close)
    rs = _reset_arr(reset, N)
    z = np.full(N, NAN)

    def one(s):
        c = d.close[s].values.astype(float)
        el, es = np.zeros(N, bool), np.zeros(N, bool)
        sl, ss = np.full(N, NAN), np.full(N, NAN)
        if N > n:
            from numpy.lib.stride_tricks import sliding_window_view
            W = sliding_window_view(c, n)                    # (N-n+1, n), row r ends at bar r+n-1
            coef = W @ P.T                                    # (rows, 3)
            fit = coef @ X.T
            ss_res = ((W - fit) ** 2).sum(1)
            ss_tot = ((W - W.mean(1, keepdims=True)) ** 2).sum(1)
            R2 = 1 - ss_res / np.where(ss_tot > 0, ss_tot, np.nan)
            a, b = coef[:, 0], coef[:, 1]
            vx = -b / np.where(a != 0, 2 * a, np.nan)
            mid = (vx > n / 3) & (vx < 2 * n / 3)
            vy = coef[:, 2] + b * vx + a * vx ** 2
            t = np.arange(n - 1, N)
            el[t] = (a > 0) & mid & (R2 >= r2) & (c[t] > W[:, 0])
            es[t] = (a < 0) & mid & (R2 >= r2) & (c[t] < W[:, 0])
            sl[t], ss[t] = vy, vy
        return _sim(c, el, sl, z, es if short else None, ss, z, int(max_hold), reset=rs)
    return _assemble(d, one)


# ---------------------------------------------------------------- Fibonacci, Elliott, harmonics
def _detect_fib(mode, lo_r, hi_r, stop_r, ext, min_atr):
    def det(seq, atr):
        out = []
        if len(seq) < 2 or np.isnan(atr):
            return out
        (t1, p1, _), (t2, p2, _) = seq[-2], seq[-1]
        if mode in ("retrace", "extension", "ote"):
            if t1 == -1 and t2 == 1 and p2 - p1 >= min_atr * atr:           # up swing L -> H
                L, H = p1, p2
                rng = H - L
                zt, zb = H - lo_r * rng, H - hi_r * rng
                stop = H - stop_r * rng if mode != "ote" else L
                tgt = H if mode == "retrace" else H + ext * rng
                out.append(("zone", 1, zb, zt, stop, tgt))
            if t1 == 1 and t2 == -1 and p1 - p2 >= min_atr * atr:           # down swing H -> L
                H, L = p1, p2
                rng = H - L
                zb, zt = L + lo_r * rng, L + hi_r * rng
                stop = L + stop_r * rng if mode != "ote" else H
                tgt = L if mode == "retrace" else L - ext * rng
                out.append(("zone", -1, zb, zt, stop, tgt))
        elif mode == "elliott" and len(seq) >= 3:
            (a, L0, _), (b, H1, _), (c_, L2, _) = seq[-3:]
            if a == -1 and b == 1 and c_ == -1 and L2 > L0 and H1 - L0 >= min_atr * atr:
                r = (H1 - L2) / (H1 - L0)
                if lo_r <= r <= hi_r:
                    out.append(("break", 1, H1, L2, L2 + 1.618 * (H1 - L0)))
            if a == 1 and b == -1 and c_ == 1 and L2 < L0 and L0 - H1 >= min_atr * atr:
                r = (L2 - H1) / (L0 - H1)
                if lo_r <= r <= hi_r:
                    out.append(("break", -1, H1, L2, L2 - 1.618 * (L0 - H1)))
        return out
    return det


HARMONIC = {   # Carney ratios: B retrace of XA, C retrace of AB, CD extension of BC, D retrace of XA
    "gartley": dict(ab=(0.568, 0.668), bc=(0.382, 0.886), cd=(1.13, 1.618), ad=(0.756, 0.816)),
    "bat": dict(ab=(0.382, 0.5), bc=(0.382, 0.886), cd=(1.618, 2.618), ad=(0.856, 0.916)),
    "butterfly": dict(ab=(0.736, 0.836), bc=(0.382, 0.886), cd=(1.618, 2.618), ad=(1.27, 1.618)),
    "crab": dict(ab=(0.382, 0.618), bc=(0.382, 0.886), cd=(2.24, 3.618), ad=(1.588, 1.648)),
}


def _harmonic_zones(pattern, seq):
    """Potential reversal zones (dir, bottom, top, stop, target) for the newest X-A-B-C (or A-B-C for AB=CD)."""
    out = []
    if pattern == "abcd":
        if len(seq) < 3:
            return out
        (ta, A, _), (tb, B, _), (tc, C, _) = seq[-3:]
        ab = abs(A - B)
        if ab <= 0:
            return out
        r = abs(C - B) / ab
        if 0.618 <= r <= 0.786:
            if ta == 1 and tb == -1 and tc == 1 and C < A:            # bullish: D = C - AB
                D = C - ab
                out.append((1, D - 0.1 * ab, D + 0.1 * ab, D - 0.3 * ab, C))
            if ta == -1 and tb == 1 and tc == -1 and C > A:
                D = C + ab
                out.append((-1, D - 0.1 * ab, D + 0.1 * ab, D + 0.3 * ab, C))
        return out
    if len(seq) < 4:
        return out
    (tx, X, _), (ta, A, _), (tb, B, _), (tc, C, _) = seq[-4:]
    xa = abs(A - X)
    if xa <= 0:
        return out
    bull = tx == -1 and ta == 1 and tb == -1 and tc == 1
    bear = tx == 1 and ta == -1 and tb == 1 and tc == -1
    if not (bull or bear):
        return out
    sgn = 1 if bull else -1
    if pattern == "cypher":
        rb = abs(A - B) / xa
        rc = abs(C - X) / xa
        if 0.382 <= rb <= 0.618 and 1.272 <= rc <= 1.414 and sgn * (C - A) > 0:
            xc = abs(C - X)
            D = C - sgn * 0.786 * xc
            out.append((sgn, D - 0.03 * xc, D + 0.03 * xc, X, C - sgn * 0.382 * abs(C - D)))
        return out
    R = HARMONIC[pattern]
    rb = abs(A - B) / xa
    bc_ = abs(C - B)
    rc = bc_ / abs(A - B) if A != B else 0
    if not (R["ab"][0] <= rb <= R["ab"][1] and R["bc"][0] <= rc <= R["bc"][1]):
        return out
    # D from the XA retracement and from the BC extension; the PRZ is their overlap
    ad = sorted([A - sgn * R["ad"][0] * xa, A - sgn * R["ad"][1] * xa])
    cd = sorted([C - sgn * R["cd"][0] * bc_, C - sgn * R["cd"][1] * bc_])
    bot, top = max(ad[0], cd[0]), min(ad[1], cd[1])
    if bot < top:
        D = (bot + top) / 2
        stop = bot - 0.2 * xa if bull else top + 0.2 * xa
        out.append((sgn, bot, top, stop, D + sgn * 0.618 * abs(A - D)))
    return out


def _zone_engine(d, zones_of, k, expiry, max_hold, short, reset, need):
    """Trade zones found at each new swing point: buy (sell) the first bar that trades into a zone and closes
    back up (down) inside or above it; stop on a close beyond `stop`; target given."""
    a_all = _atr(d, 14).shift(1)
    N = len(d.close)
    rs = _reset_arr(reset, N)

    def one(s):
        o, h, l, c = (getattr(d, f)[s].values for f in ("open", "high", "low", "close"))
        a = a_all[s].values
        ev = pivot_events(h, l, max(1, int(k)))
        el, es = np.zeros(N, bool), np.zeros(N, bool)
        sl, tl, ss, ts = (np.full(N, NAN) for _ in range(4))
        seq, armed, j = [], [], 0
        for t in range(N):
            changed = False
            while j < len(ev) and ev[j][0] == t:
                _, typ, price, p = ev[j]
                if seq and seq[-1][0] == typ:
                    if (typ == 1 and price > seq[-1][1]) or (typ == -1 and price < seq[-1][1]):
                        seq[-1] = (typ, price, p)
                        changed = True
                else:
                    seq.append((typ, price, p))
                    changed = True
                j += 1
            if changed:
                armed = [z for z in armed if t - z[-1] <= expiry]
                if len(seq) >= need:
                    for z in zones_of(seq[-8:], a[t]):
                        armed.append((*z, t))
            keep = []
            for z in armed:
                kind = z[0]
                if t - z[-1] > expiry:
                    continue
                if kind == "break":
                    _, dr, trig, stop, tgt, born = z
                    if (dr > 0 and c[t] < stop) or (dr < 0 and c[t] > stop):
                        continue
                    if dr > 0 and c[t] > trig:
                        el[t], sl[t], tl[t] = True, stop, tgt
                        continue
                    if dr < 0 and c[t] < trig:
                        es[t], ss[t], ts[t] = True, stop, tgt
                        continue
                else:
                    _, dr, bot, top, stop, tgt, born = z
                    if (dr > 0 and c[t] < stop) or (dr < 0 and c[t] > stop):
                        continue
                    if dr > 0 and l[t] <= top and c[t] >= bot and c[t] > o[t]:
                        el[t], sl[t], tl[t] = True, stop, tgt
                        continue
                    if dr < 0 and h[t] >= bot and c[t] <= top and c[t] < o[t]:
                        es[t], ss[t], ts[t] = True, stop, tgt
                        continue
                keep.append(z)
            armed = keep[-20:]
        return _sim(c, el, sl, tl, es if short else None, ss, ts, int(max_hold), reset=rs)
    return _assemble(d, one)


@pa
def fib_rule(d, mode="retrace", k=5, lo=0.5, hi=0.618, stop=0.786, ext=0.618, min_atr=3.0, expiry=30, max_hold=30,
             short=False, reset=None):
    """Fibonacci rules on the last confirmed swing (at least min_atr ATR long).
    retrace: buy a bullish bar in the 50-61.8% retracement of an up swing, stop below 78.6%, target the swing high.
    extension: same entry, target the 1.618 extension (ext = 0.618 beyond the high; 0.272 = the 1.272 level).
    ote: ICT optimal trade entry - the 62-79% zone (set lo=0.62, hi=0.79), stop below the swing low.
    elliott: Elliott wave 3 - an up swing (wave 1), a pullback holding above its start that retraces lo..hi of it
    (wave 2, default 38.2-78.6% when lo=0.382, hi=0.786), then a close above the wave-1 high; target 1.618 x wave 1."""
    det = _detect_fib(mode, lo, hi, stop, ext, min_atr)

    def zones(seq, atr):
        return [z for z in det(seq, atr)]
    return _zone_engine(d, zones, k, expiry, max_hold, short, reset, need=3 if mode == "elliott" else 2)


@pa
def harmonic(d, pattern="gartley", k=5, expiry=30, max_hold=20, short=False, reset=None):
    """Harmonic patterns (Carney): gartley, bat, butterfly, crab, cypher and abcd. From the newest confirmed
    X-A-B-C swings with the pattern's ratios, the potential reversal zone for D is where the XA retracement and
    the BC extension overlap; buy a bullish bar inside it (sell a bearish one for bearish patterns if short),
    stop beyond the zone, target a 61.8% retracement of AD."""
    def zones(seq, atr):
        return [("zone", *z) for z in _harmonic_zones(pattern, seq)]
    return _zone_engine(d, zones, k, expiry, max_hold, short, reset, need=3 if pattern == "abcd" else 4)


# ---------------------------------------------------------------- bar breakouts (161-200)
def _prev_period(d: MarketData, freq: str):
    """High/low of the previous COMPLETED week ('W') or month ('M') on every bar."""
    per = d.close.index.to_period(freq)
    hi = d.high.groupby(per).max().shift(1)
    lo = d.low.groupby(per).min().shift(1)
    return hi.reindex(per).set_axis(d.close.index), lo.reindex(per).set_axis(d.close.index)


@pa
def bar_breakout(d, kind="prev_week", n=20, max_hold=10, trend=0, short=False, reset=None):
    """Bar-pattern breakouts and their failures.
    prev_day / prev_week / prev_month: buy a close above the previous day's / completed week's / month's high,
    exit on a close below that period's low. inside_day: after an inside bar, buy a close above the mother bar's
    high, stop below its low. outside_day: Williams outside-day reversal - an outside bar closing below the prior
    low is bought (stop below its low). nr4: narrowest range of 4 bars, then a close above its high. three_bar:
    close above the highest high of the 3 previous bars after 3 lower highs. turtle_soup (Raschke & Connors): a
    new n-bar low made at least 4 bars after the previous n-bar low, closing back above that earlier low.
    failed_breakout: a close above the n-bar high that falls back below the breakout level within 3 bars is sold
    (and the mirror bought). vcp (Minervini): three successively shallower pullbacks (from swing points) on
    shrinking volume, then a close above the last swing high. compression: ATR(5)/ATR(50) < 0.6, then a close
    above the n-bar high."""
    o, h, l, c, v = d.open, d.high, d.low, d.close, d.volume
    N = len(c)
    nn = max(2, int(n))
    z = pd.DataFrame(NAN, index=c.index, columns=c.columns)
    xl = xs = None
    if kind in ("prev_day", "prev_week", "prev_month"):
        if kind == "prev_day":
            ph, pl = h.shift(1), l.shift(1)
        else:
            ph, pl = _prev_period(d, "W" if kind == "prev_week" else "M")
        el, es = c > ph, c < pl
        sl, ss, tl, ts = z, z, z, z
        xl, xs = c < pl, c > ph
        mh = 0
    elif kind == "inside_day":
        ins = (h.shift(1) < h.shift(2)) & (l.shift(1) > l.shift(2))
        el, es = ins & (c > h.shift(2)), ins & (c < l.shift(2))
        sl, ss, tl, ts = l.shift(2), h.shift(2), z, z
        mh = max_hold
    elif kind == "outside_day":
        out_ = (h > h.shift(1)) & (l < l.shift(1))
        el, es = out_ & (c < l.shift(1)), out_ & (c > h.shift(1))
        sl, ss, tl, ts = l - 0.0 * l, h, z, z
        xl, xs = c > h.shift(1), c < l.shift(1)
        mh = max_hold
    elif kind == "nr4":
        rng = h - l
        nr = rng <= rng.rolling(4).min()
        el, es = nr.shift(1) & (c > h.shift(1)), nr.shift(1) & (c < l.shift(1))
        sl, ss, tl, ts = l.shift(1), h.shift(1), z, z
        mh = max_hold
    elif kind == "three_bar":
        lower = (h.shift(1) < h.shift(2)) & (h.shift(2) < h.shift(3))
        higher = (l.shift(1) > l.shift(2)) & (l.shift(2) > l.shift(3))
        el = lower & (c > h.shift(1).rolling(3).max())
        es = higher & (c < l.shift(1).rolling(3).min())
        sl, ss, tl, ts = l.rolling(3).min(), h.rolling(3).max(), z, z
        mh = max_hold
    elif kind == "turtle_soup":
        prior_low = l.rolling(nn).min().shift(1)
        age = l.shift(1).rolling(nn).apply(lambda x: nn - 1 - np.argmin(x), raw=True)
        el = (l < prior_low) & (age >= 4) & (c > prior_low)
        prior_high = h.rolling(nn).max().shift(1)
        age_h = h.shift(1).rolling(nn).apply(lambda x: nn - 1 - np.argmax(x), raw=True)
        es = (h > prior_high) & (age_h >= 4) & (c < prior_high)
        sl, ss, tl, ts = l, h, z, z
        mh = max_hold
    elif kind == "failed_breakout":
        lvl_h = h.rolling(nn).max().shift(1)
        lvl_l = l.rolling(nn).min().shift(1)
        brk_up = c > lvl_h
        brk_dn = c < lvl_l
        # level of a breakout in the last 3 bars, and the close falling back below it
        es = pd.DataFrame(False, index=c.index, columns=c.columns)
        el = es.copy()
        for j in (1, 2, 3):
            es |= brk_up.shift(j, fill_value=False) & (c < lvl_h.shift(j))
            el |= brk_dn.shift(j, fill_value=False) & (c > lvl_l.shift(j))
        sl, ss = l.rolling(4).min(), h.rolling(4).max()
        tl, ts = z, z
        mh = max_hold
    elif kind == "vcp":
        from .price_action import swings
        sw = swings(d, 3)
        depth1 = (sw["h1"] - sw["l1"]) / sw["h1"]
        depth0 = (sw["h2"] - sw["l2"]) / sw["h2"]
        vol_dn = v.rolling(10).mean() < v.rolling(50).mean()
        el = (depth1 < depth0 * 0.7) & (depth1 < 0.1) & vol_dn & (c > sw["h1"]) & (c.shift(1) <= sw["h1"].shift(1))
        es = pd.DataFrame(False, index=c.index, columns=c.columns)
        sl, ss, tl, ts = sw["l1"], z, z, z
        mh = 0
        xl = c < _atr(d, 14) * 0 + c.rolling(50).mean()
    elif kind == "compression":
        a5, a50 = _atr(d, 5), _atr(d, 50)
        sq = (a5 / a50 < 0.6).astype(float).rolling(5).max() > 0
        el, es = sq & (c > h.rolling(nn).max().shift(1)), sq & (c < l.rolling(nn).min().shift(1))
        sl, ss, tl, ts = l.rolling(nn).min().shift(1), h.rolling(nn).max().shift(1), z, z
        mh = max_hold
    else:
        raise ValueError(kind)
    el = el & _trend_ok(d, trend)
    rs = _reset_arr(reset, N)

    def one(s):
        return _sim(c[s].values, el[s].fillna(False).values, sl[s].values, tl[s].values,
                    es[s].fillna(False).values if short else None, ss[s].values, ts[s].values, int(mh),
                    exit_l=None if xl is None else xl[s].fillna(False).values,
                    exit_s=None if xs is None else xs[s].fillna(False).values, reset=rs)
    return _assemble(d, one)
