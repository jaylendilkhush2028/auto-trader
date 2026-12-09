"""Strategies Jaylen builds himself in the dashboard ("Build your own strategy").

A built strategy is a small JSON spec: which ETFs, which bar size, and entry / exit rules written in a
Pine Script-like expression language, e.g.

    {"name": "user_rsi2_spy", "symbols": ["SPY"], "timeframe": "1d",
     "entry": "ta.rsi(close, 2) < 10 and close > ta.sma(close, 200)",
     "exit": "ta.rsi(close, 2) > 70", "stop_loss": 0.05}

`add(spec)` checks it, writes strategies/candidates/user_<name>.py (a few lines that point at this module)
and logs it in research/log.jsonl, so it goes through exactly the same backtest -> Monte Carlo ->
black-day -> forward-test pipeline, with the same pass rules, as every other idea.

Safety: rules are parsed by a small hand-written parser into a tree and evaluated with pandas. Nothing is
ever passed to eval/exec, only whitelisted names and functions exist, every function looks backwards in
time, and history references like close[1] only accept a whole number >= 0 (no peeking at future bars).
"""
from __future__ import annotations

import json
import re
from datetime import date

import numpy as np
import pandas as pd

from .strategy import MarketData, Strategy

PREFIX = "user_"
TIMEFRAMES = ("1d", "1h", "30m", "15m", "5m", "1m")
MAX_LEN = 1000          # longest lookback any function accepts
MAX_EXPR = 600          # characters per rule
SYMBOL_RE = re.compile(r"^[A-Z][A-Z0-9.\-]{0,9}$")


class SpecError(ValueError):
    """A rule or setting in a built strategy that can't be used (message is shown to Jaylen)."""


# ------------------------------------------------------------------ tokenizer + parser
_TOKEN = re.compile(r"\s*(?:(\d+\.?\d*(?:[eE][-+]?\d+)?|\.\d+)|([A-Za-z_][A-Za-z0-9_.]*)|(==|!=|<=|>=|&&|\|\||[-+*/%<>()\[\],?:!]))")
_WORDS = {"and": "and", "or": "or", "not": "not", "&&": "and", "||": "or", "!": "not"}


def _tokens(src: str) -> list[tuple[str, object]]:
    src = src.strip()
    if not src:
        raise SpecError("empty rule")
    if len(src) > MAX_EXPR:
        raise SpecError(f"rule is longer than {MAX_EXPR} characters")
    out, i = [], 0
    while i < len(src):
        m = _TOKEN.match(src, i)
        if not m or m.end() == i:
            rest = src[i:].strip()
            if not rest:
                break
            raise SpecError(f"can't read '{rest[:20]}'")
        num, name, op = m.groups()
        if num is not None:
            out.append(("num", float(num)))
        elif name is not None:
            low = name.lower()
            out.append(("op", _WORDS[low]) if low in _WORDS else ("name", low))
        elif op is not None:
            out.append(("op", _WORDS.get(op, op)))
        i = m.end()
    out.append(("end", None))
    return out


class _Parser:
    """Precedence (low -> high): ?: , or, and, not, comparisons, + -, * / %, unary -, call / [n]."""

    def __init__(self, src: str):
        self.t, self.i = _tokens(src), 0

    def peek(self, kind=None, val=None):
        k, v = self.t[self.i]
        return (kind is None or k == kind) and (val is None or v == val)

    def take(self, kind=None, val=None):
        if not self.peek(kind, val):
            k, v = self.t[self.i]
            raise SpecError(f"expected {val or kind} but found {v if v is not None else 'the end'}")
        tok = self.t[self.i]
        self.i += 1
        return tok

    def parse(self):
        node = self.ternary()
        if not self.peek("end"):
            raise SpecError(f"unexpected '{self.t[self.i][1]}'")
        return node

    def ternary(self):
        c = self.orx()
        if self.peek("op", "?"):
            self.take()
            a = self.ternary()
            self.take("op", ":")
            b = self.ternary()
            return ("if", c, a, b)
        return c

    def orx(self):
        n = self.andx()
        while self.peek("op", "or"):
            self.take()
            n = ("or", n, self.andx())
        return n

    def andx(self):
        n = self.notx()
        while self.peek("op", "and"):
            self.take()
            n = ("and", n, self.notx())
        return n

    def notx(self):
        if self.peek("op", "not"):
            self.take()
            return ("not", self.notx())
        return self.cmp()

    def cmp(self):
        n = self.add()
        while any(self.peek("op", o) for o in ("<", ">", "<=", ">=", "==", "!=")):
            op = self.take()[1]
            n = ("cmp", op, n, self.add())
        return n

    def add(self):
        n = self.mul()
        while self.peek("op", "+") or self.peek("op", "-"):
            op = self.take()[1]
            n = ("bin", op, n, self.mul())
        return n

    def mul(self):
        n = self.unary()
        while any(self.peek("op", o) for o in ("*", "/", "%")):
            op = self.take()[1]
            n = ("bin", op, n, self.unary())
        return n

    def unary(self):
        if self.peek("op", "-"):
            self.take()
            return ("neg", self.unary())
        if self.peek("op", "+"):
            self.take()
            return self.unary()
        return self.postfix()

    def postfix(self):
        n = self.primary()
        while self.peek("op", "["):
            self.take()
            k = self.take("num")[1]
            if k != int(k) or k < 0 or k > MAX_LEN:
                raise SpecError("history like close[1] needs a whole number from 0 up (no future bars)")
            self.take("op", "]")
            n = ("lag", n, int(k))
        return n

    def primary(self):
        if self.peek("num"):
            return ("num", self.take()[1])
        if self.peek("op", "("):
            self.take()
            n = self.ternary()
            self.take("op", ")")
            return n
        if self.peek("name"):
            name = _canon(self.take()[1])
            if self.peek("op", "("):
                self.take()
                args = []
                if not self.peek("op", ")"):
                    args.append(self.ternary())
                    while self.peek("op", ","):
                        self.take()
                        args.append(self.ternary())
                self.take("op", ")")
                if name not in FUNCS:
                    raise SpecError(f"unknown function '{name}'. Available: {', '.join(sorted(FUNCS))}")
                lo, hi, _ = FUNCS[name]
                if not lo <= len(args) <= hi:
                    raise SpecError(f"{name}() takes {lo if lo == hi else f'{lo} to {hi}'} values, got {len(args)}")
                return ("call", name, args)
            if name in ("true", "false"):
                return ("num", 1.0 if name == "true" else 0.0)
            if name not in SERIES:
                raise SpecError(f"unknown name '{name}'. Available: {', '.join(sorted(SERIES))}")
            return ("var", name)
        k, v = self.t[self.i]
        raise SpecError(f"unexpected '{v if v is not None else 'end of rule'}'")


def _canon(name: str) -> str:
    for pre in ("ta.", "math.", "strategy."):
        if name.startswith(pre):
            name = name[len(pre):]
    return name


def parse(src: str):
    return _Parser(src).parse()


# ------------------------------------------------------------------ evaluation
SERIES = {"open", "high", "low", "close", "volume", "hl2", "hlc3", "ohlc4", "hour", "minute", "time_of_day",
          "dayofweek", "dayofmonth", "month", "session_open", "prev_close", "vwap", "bar_index"}

# name: (min args, max args, description shown in the builder's help)
FUNCS = {
    "sma": (2, 2, "sma(x, n) simple moving average"), "ema": (2, 2, "ema(x, n) exponential average"),
    "rma": (2, 2, "rma(x, n) Wilder average"), "wma": (2, 2, "wma(x, n) weighted average"),
    "rsi": (2, 2, "rsi(x, n) relative strength index 0-100"), "atr": (1, 1, "atr(n) average true range"),
    "highest": (1, 2, "highest(x, n) highest value of the last n bars (highest(n) uses high)"),
    "lowest": (1, 2, "lowest(x, n) lowest value of the last n bars (lowest(n) uses low)"),
    "stdev": (2, 2, "stdev(x, n) standard deviation"), "roc": (2, 2, "roc(x, n) % change over n bars"),
    "change": (1, 2, "change(x, n=1) x minus x n bars ago"), "mom": (2, 2, "mom(x, n) x minus x n bars ago"),
    "crossover": (2, 2, "crossover(a, b) a crosses above b"), "crossunder": (2, 2, "crossunder(a, b) a crosses below b"),
    "cross": (2, 2, "cross(a, b) a crosses b either way"),
    "rising": (2, 2, "rising(x, n) x went up n bars in a row"), "falling": (2, 2, "falling(x, n) x went down n bars in a row"),
    "bb_upper": (3, 3, "bb_upper(x, n, mult) upper Bollinger band"), "bb_lower": (3, 3, "bb_lower(x, n, mult) lower Bollinger band"),
    "bb_basis": (2, 2, "bb_basis(x, n) Bollinger middle line"),
    "macd": (3, 3, "macd(x, fast, slow) MACD line"), "macd_signal": (4, 4, "macd_signal(x, fast, slow, signal)"),
    "macd_hist": (4, 4, "macd_hist(x, fast, slow, signal)"),
    "stoch": (1, 1, "stoch(n) stochastic %K 0-100"), "zscore": (2, 2, "zscore(x, n) distance from the n-bar mean in standard deviations"),
    "abs": (1, 1, "abs(x)"), "max": (2, 2, "max(a, b)"), "min": (2, 2, "min(a, b)"), "nz": (1, 2, "nz(x, v=0) replace missing values"),
    "log": (1, 1, "log(x)"), "sqrt": (1, 1, "sqrt(x)"),
}
_INTRADAY_ONLY = {"hour", "minute", "time_of_day", "session_open", "prev_close", "vwap"}


def _n(v, fn: str) -> int:
    if isinstance(v, pd.DataFrame) or v != int(v) or not 1 <= v <= MAX_LEN:
        raise SpecError(f"{fn}(): the length must be a whole number from 1 to {MAX_LEN}")
    return int(v)


class _Ctx:
    def __init__(self, data: MarketData, intraday: bool):
        self.d, self.intraday, self.like = data, intraday, data.close

    def frame(self, v) -> pd.DataFrame:
        if isinstance(v, pd.DataFrame):
            return v
        return pd.DataFrame(float(v), index=self.like.index, columns=self.like.columns)

    def bool(self, v):
        if isinstance(v, pd.DataFrame):
            return v.fillna(0).astype(bool) if v.dtypes.apply(lambda t: t != bool).any() else v
        return bool(v)

    def by_index(self, values) -> pd.DataFrame:
        arr = np.asarray(values, dtype=float)
        return pd.DataFrame(np.repeat(arr[:, None], self.like.shape[1], axis=1), index=self.like.index,
                            columns=self.like.columns)

    def var(self, name: str):
        d, idx = self.d, self.like.index
        if name in _INTRADAY_ONLY and not self.intraday:
            raise SpecError(f"'{name}' only works on hourly or minute bars")
        if name in ("open", "high", "low", "close", "volume"):
            return getattr(d, name)
        if name == "hl2":
            return (d.high + d.low) / 2
        if name == "hlc3":
            return (d.high + d.low + d.close) / 3
        if name == "ohlc4":
            return (d.open + d.high + d.low + d.close) / 4
        if name == "hour":
            return self.by_index(idx.hour)
        if name == "minute":
            return self.by_index(idx.minute)
        if name == "time_of_day":
            return self.by_index(idx.hour * 60 + idx.minute)
        if name == "dayofweek":   # Pine numbering: 1 = Sunday ... 7 = Saturday
            return self.by_index((idx.dayofweek + 1) % 7 + 1)
        if name == "dayofmonth":
            return self.by_index(idx.day)
        if name == "month":
            return self.by_index(idx.month)
        if name == "bar_index":
            return self.by_index(np.arange(len(idx)))
        from . import intraday as I
        if name == "session_open":
            return I.session_open(d)
        if name == "prev_close":
            return I.prev_session_close(d)
        if name == "vwap":
            return I.vwap(d)
        raise SpecError(f"unknown name '{name}'")

    def call(self, fn: str, args: list):
        lo, hi, _ = FUNCS[fn]
        if not lo <= len(args) <= hi:
            raise SpecError(f"{fn}() takes {lo if lo == hi else f'{lo} to {hi}'} values, got {len(args)}")
        F = self.frame
        if fn in ("sma", "bb_basis"):
            return F(args[0]).rolling(_n(args[1], fn)).mean()
        if fn == "ema":
            return F(args[0]).ewm(span=_n(args[1], fn), adjust=False).mean()
        if fn == "rma":
            return F(args[0]).ewm(alpha=1 / _n(args[1], fn), adjust=False).mean()
        if fn == "wma":
            n = _n(args[1], fn)
            w = np.arange(1, n + 1, dtype=float)
            return F(args[0]).rolling(n).apply(lambda x: float(np.dot(x, w) / w.sum()), raw=True)
        if fn == "rsi":
            from .indicators import rsi
            return rsi(F(args[0]), _n(args[1], fn))
        if fn == "atr":
            n, d = _n(args[0], fn), self.d
            pc = d.close.shift(1)
            tr = np.fmax(np.fmax(d.high - d.low, (d.high - pc).abs()), (d.low - pc).abs())
            return tr.ewm(alpha=1 / n, adjust=False).mean()
        if fn in ("highest", "lowest"):
            if len(args) == 1:
                src, n = (self.d.high if fn == "highest" else self.d.low), args[0]
            else:
                src, n = args[0], args[1]
            r = F(src).rolling(_n(n, fn))
            return r.max() if fn == "highest" else r.min()
        if fn == "stdev":
            return F(args[0]).rolling(_n(args[1], fn)).std(ddof=0)
        if fn == "zscore":
            x, n = F(args[0]), _n(args[1], fn)
            return (x - x.rolling(n).mean()) / x.rolling(n).std(ddof=0).replace(0, np.nan)
        if fn == "roc":
            x, n = F(args[0]), _n(args[1], fn)
            return 100 * (x / x.shift(n) - 1)
        if fn in ("change", "mom"):
            n = _n(args[1], fn) if len(args) > 1 else 1
            x = F(args[0])
            return x - x.shift(n)
        if fn in ("crossover", "crossunder", "cross"):
            a, b = F(args[0]), F(args[1])
            up = (a > b) & (a.shift(1) <= b.shift(1))
            dn = (a < b) & (a.shift(1) >= b.shift(1))
            return up if fn == "crossover" else dn if fn == "crossunder" else up | dn
        if fn in ("rising", "falling"):
            x, n = F(args[0]), _n(args[1], fn)
            step = (x.diff() > 0) if fn == "rising" else (x.diff() < 0)
            return step.astype(float).rolling(n).sum() >= n
        if fn in ("bb_upper", "bb_lower"):
            x, n, k = F(args[0]), _n(args[1], fn), args[2]
            if isinstance(k, pd.DataFrame):
                raise SpecError(f"{fn}(): the band width must be a number")
            m, s = x.rolling(n).mean(), x.rolling(n).std(ddof=0)
            return m + k * s if fn == "bb_upper" else m - k * s
        if fn in ("macd", "macd_signal", "macd_hist"):
            x, f, s = F(args[0]), _n(args[1], fn), _n(args[2], fn)
            line = x.ewm(span=f, adjust=False).mean() - x.ewm(span=s, adjust=False).mean()
            if fn == "macd":
                return line
            sig = line.ewm(span=_n(args[3], fn), adjust=False).mean()
            return sig if fn == "macd_signal" else line - sig
        if fn == "stoch":
            n, d = _n(args[0], fn), self.d
            hh, ll = d.high.rolling(n).max(), d.low.rolling(n).min()
            return 100 * (d.close - ll) / (hh - ll).replace(0, np.nan)
        if fn == "abs":
            return args[0].abs() if isinstance(args[0], pd.DataFrame) else abs(args[0])
        if fn in ("max", "min"):
            a, b = args
            if not isinstance(a, pd.DataFrame) and not isinstance(b, pd.DataFrame):
                return max(a, b) if fn == "max" else min(a, b)
            a, b = F(a), F(b)
            return a.where((a >= b) if fn == "max" else (a <= b), b)
        if fn == "nz":
            v = args[1] if len(args) > 1 else 0.0
            return args[0].fillna(v) if isinstance(args[0], pd.DataFrame) else args[0]
        if fn == "log":
            return np.log(F(args[0]).where(F(args[0]) > 0))
        if fn == "sqrt":
            return np.sqrt(F(args[0]).clip(lower=0))
        raise SpecError(f"unknown function '{fn}'")

    def ev(self, node):
        k = node[0]
        if k == "num":
            return node[1]
        if k == "var":
            return self.var(node[1])
        if k == "call":
            return self.call(node[1], [self.ev(a) for a in node[2]])
        if k == "lag":
            v = self.ev(node[1])
            return v.shift(node[2]) if isinstance(v, pd.DataFrame) else v
        if k == "neg":
            return -self.ev(node[1])
        if k == "not":
            v = self.bool(self.ev(node[1]))
            return ~v if isinstance(v, pd.DataFrame) else not v
        if k in ("and", "or"):
            a, b = self.bool(self.ev(node[1])), self.bool(self.ev(node[2]))
            if isinstance(a, pd.DataFrame) or isinstance(b, pd.DataFrame):
                a, b = self.frame(a).astype(bool), self.frame(b).astype(bool)
                return a & b if k == "and" else a | b
            return (a and b) if k == "and" else (a or b)
        if k == "cmp":
            op, a, b = node[1], self.ev(node[2]), self.ev(node[3])
            if isinstance(a, pd.DataFrame) or isinstance(b, pd.DataFrame):
                a, b = self.frame(a), self.frame(b)
            return {"<": lambda: a < b, ">": lambda: a > b, "<=": lambda: a <= b, ">=": lambda: a >= b,
                    "==": lambda: a == b, "!=": lambda: a != b}[op]()
        if k == "bin":
            op, a, b = node[1], self.ev(node[2]), self.ev(node[3])
            if op == "/":
                if isinstance(b, pd.DataFrame):
                    b = b.replace(0, np.nan)
                elif b == 0:
                    raise SpecError("division by zero")
            if op == "%" and not isinstance(b, pd.DataFrame) and b == 0:
                raise SpecError("division by zero")
            return {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b, "/": lambda: a / b,
                    "%": lambda: a % b}[op]()
        if k == "if":
            c = self.bool(self.ev(node[1]))
            a, b = self.ev(node[2]), self.ev(node[3])
            if not isinstance(c, pd.DataFrame):
                return a if c else b
            return self.frame(b).where(~c, self.frame(a))
        raise SpecError(f"bad rule part {k}")


def evaluate(src: str, data: MarketData, intraday: bool = False) -> pd.DataFrame:
    """A rule as a True/False table (dates x symbols)."""
    ctx = _Ctx(data, intraday)
    v = ctx.ev(parse(src))
    if not isinstance(v, pd.DataFrame):
        v = ctx.frame(1.0 if v else 0.0)
    return v.fillna(0).astype(bool) if v.dtypes.apply(lambda t: t != bool).any() else v


# ------------------------------------------------------------------ positions
def positions(entry, exit_, short_entry, short_exit, close: pd.DataFrame, stop_loss=None, take_profit=None,
              max_bars=None, session_start=None) -> pd.DataFrame:
    """+1 long / -1 short / 0 flat on each bar, decided at the bar's close from that bar's rules only.

    - entry opens a long; exit closes it. With no exit rule the long lasts while entry stays true.
    - short_entry / short_exit work the same way for shorts; a short entry also closes a long (and the
      other way round), like Pine's strategy.entry reversals.
    - stop_loss / take_profit are fractions of the entry bar's close; max_bars caps the holding time.
    - session_start (intraday, flat overnight): every session starts flat, because the engine sells at
      the close.
    """
    shape = close.shape
    E = entry.values if entry is not None else np.zeros(shape, bool)
    X = exit_.values if exit_ is not None else None
    SE = short_entry.values if short_entry is not None else np.zeros(shape, bool)
    SX = short_exit.values if short_exit is not None else None
    C = close.values
    out = np.zeros(shape)
    for j in range(shape[1]):
        pos, px, age = 0, np.nan, 0
        for i in range(shape[0]):
            if session_start is not None and session_start[i]:
                pos, age = 0, 0
            c = C[i, j]
            if pos != 0:
                age += 1
                ret = (c / px - 1) * pos if px == px and px else 0.0
                done = False
                if pos > 0:
                    done = bool(X[i, j]) if X is not None else not E[i, j]
                    done = done or bool(SE[i, j])
                else:
                    done = bool(SX[i, j]) if SX is not None else not SE[i, j]
                    done = done or bool(E[i, j])
                if stop_loss and ret <= -stop_loss:
                    done = True
                if take_profit and ret >= take_profit:
                    done = True
                if max_bars and age >= max_bars:
                    done = True
                if done:
                    flip = (pos > 0 and SE[i, j]) or (pos < 0 and E[i, j])
                    pos = (-pos if flip else 0)
                    px, age = (c if flip else np.nan), 0
                    out[i, j] = pos
                    continue
            elif c == c:
                if E[i, j]:
                    pos, px, age = 1, c, 0
                elif SE[i, j]:
                    pos, px, age = -1, c, 0
            out[i, j] = pos
    return pd.DataFrame(out, index=close.index, columns=close.columns)


class CustomStrategy(Strategy):
    """Base for strategies built in the dashboard. Subclasses only set `spec`."""
    spec: dict = {}

    def __init__(self):
        s = self.spec
        self.symbols = list(s.get("symbols", []))
        self.timeframe = s.get("timeframe", "1d")
        self.flat_overnight = bool(s.get("flat_overnight", True))
        self.description = s.get("description", "")
        self.source = s.get("source", "Built in the dashboard")
        self.params = {k: s.get(k) for k in ("entry", "exit", "short_entry", "short_exit", "size",
                                              "stop_loss", "take_profit", "max_bars") if s.get(k) not in (None, "")}
        self.rebalance = "every bar" if self.timeframe != "1d" else "daily"

    def weights(self, data: MarketData) -> pd.DataFrame:
        s, intraday = self.spec, self.timeframe != "1d"
        d = data.subset(self.symbols) if self.symbols else data
        rule = lambda k: evaluate(s[k], d, intraday) if s.get(k) else None  # noqa: E731
        start = None
        if intraday and self.flat_overnight:
            from .intraday import first_bar_mask
            start = first_bar_mask(d.close.index)
        pos = positions(rule("entry"), rule("exit"), rule("short_entry"), rule("short_exit"), d.close,
                        s.get("stop_loss"), s.get("take_profit"), s.get("max_bars"), start)
        n = max(1, d.close.shape[1])
        return pos * float(s.get("size", 1.0)) / n


# ------------------------------------------------------------------ spec checks + files
def _num(v, name, lo, hi, allow_none=True):
    if v in (None, "") and allow_none:
        return None
    try:
        f = float(v)
    except (TypeError, ValueError):
        raise SpecError(f"{name} must be a number") from None
    if not lo <= f <= hi:
        raise SpecError(f"{name} must be between {lo} and {hi}")
    return f


def slug(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "_", str(text).lower()).strip("_")
    s = re.sub(r"^(user_)+", "", s)
    return (s or "strategy")[:40].strip("_")


def clean(spec: dict) -> dict:
    """Check a spec and return the normalised version (raises SpecError with a plain message)."""
    if not isinstance(spec, dict):
        raise SpecError("the strategy must be a JSON object")
    out = {"name": PREFIX + slug(spec.get("name") or spec.get("description") or "strategy")}
    syms = spec.get("symbols") or []
    if isinstance(syms, str):
        syms = re.split(r"[\s,]+", syms)
    syms = [str(x).strip().upper() for x in syms if str(x).strip()]
    if not syms:
        raise SpecError("list at least one ETF or stock symbol, e.g. SPY")
    if len(syms) > 30:
        raise SpecError("at most 30 symbols")
    bad = [x for x in syms if not SYMBOL_RE.match(x)]
    if bad:
        raise SpecError(f"not a ticker symbol: {', '.join(bad)}")
    out["symbols"] = list(dict.fromkeys(syms))
    tf = str(spec.get("timeframe") or "1d").lower()
    tf = {"daily": "1d", "d": "1d", "1day": "1d", "60m": "1h", "hourly": "1h", "1min": "1m", "minute": "1m",
          "5min": "5m", "15min": "15m", "30min": "30m"}.get(tf, tf)
    if tf not in TIMEFRAMES:
        raise SpecError(f"bar size must be one of {', '.join(TIMEFRAMES)}")
    out["timeframe"] = tf
    intraday = tf != "1d"
    for k in ("entry", "exit", "short_entry", "short_exit"):
        v = str(spec.get(k) or "").strip()
        if v:
            tree = parse(v)  # syntax + names
            names = _names(tree)
            if not intraday and names & _INTRADAY_ONLY:
                raise SpecError(f"'{sorted(names & _INTRADAY_ONLY)[0]}' only works on hourly or minute bars")
            out[k] = v
    if not out.get("entry") and not out.get("short_entry"):
        raise SpecError("add an entry rule (when to buy) or a short entry rule")
    out["size"] = _num(spec.get("size", 1.0), "size", 0.05, 1.0, allow_none=False)
    out["stop_loss"] = _num(spec.get("stop_loss"), "stop loss", 0.001, 0.9)
    out["take_profit"] = _num(spec.get("take_profit"), "take profit", 0.001, 10)
    mb = _num(spec.get("max_bars"), "max bars held", 1, 100000)
    out["max_bars"] = int(mb) if mb else None
    out["flat_overnight"] = bool(spec.get("flat_overnight", True)) if intraday else False
    out["description"] = str(spec.get("description") or "").strip()[:400] or _describe(out)
    how = str(spec.get("built_from") or "parameters")
    out["built_from"] = how if how in ("words", "pine", "parameters", "json") else "parameters"
    out["source"] = f"Built by Jaylen in the dashboard ({ {'words': 'plain words', 'pine': 'Pine Script'}.get(out['built_from'], out['built_from']) })"
    if spec.get("input"):
        out["input"] = str(spec["input"])[:4000]
    return {k: v for k, v in out.items() if v not in (None, "")}


def _names(tree) -> set:
    found = set()

    def walk(n):
        if isinstance(n, tuple):
            if n[0] == "var":
                found.add(n[1])
            for c in n[1:]:
                if isinstance(c, (tuple, list)):
                    walk(c) if isinstance(c, tuple) else [walk(x) for x in c]
    walk(tree)
    return found


def _describe(s: dict) -> str:
    bits = [f"Buy {', '.join(s['symbols'])} when {s['entry']}" if s.get("entry") else f"Short {', '.join(s['symbols'])} when {s['short_entry']}"]
    if s.get("exit"):
        bits.append(f"sell when {s['exit']}")
    if s.get("stop_loss"):
        bits.append(f"stop loss {s['stop_loss']:.1%}")
    return "; ".join(bits) + f" ({s['timeframe']} bars)."


def check(spec: dict, data: MarketData | None = None) -> dict:
    """clean() + run the rules once on test data, so a broken rule never reaches the pipeline."""
    out = clean(spec)
    if data is None:
        data = _sample_data(out["symbols"], out["timeframe"])
    cls = type("Built", (CustomStrategy,), {"spec": out})
    w = cls().target(data)
    if w.isna().any().any():
        raise SpecError("the rules produced missing values")
    return out


def _sample_data(symbols: list[str], tf: str) -> MarketData:
    rng = np.random.default_rng(7)
    if tf == "1d":
        idx = pd.bdate_range("2018-01-01", periods=600)
    else:
        step = {"1h": "60min", "30m": "30min", "15m": "15min", "5m": "5min", "1m": "1min"}[tf]
        days = pd.bdate_range("2024-01-02", periods=8 if tf == "1m" else 40)
        idx = pd.DatetimeIndex([t for d in days for t in pd.date_range(d + pd.Timedelta("9h30min"),
                                                                       d + pd.Timedelta("15h59min"), freq=step)])
    frames = {}
    for s in symbols:
        c = 100 * np.exp(np.cumsum(rng.normal(0.0002, 0.01, len(idx))))
        frames[s] = pd.DataFrame({"open": c * 0.999, "high": c * 1.004, "low": c * 0.996, "close": c,
                                  "volume": 1e6}, index=idx)
    return MarketData.from_bars(frames)


def render(spec: dict) -> str:
    """The candidate file for a checked spec (the spec is written as a Python literal, never as code)."""
    import pprint
    body = pprint.pformat(spec, indent=4, width=110, sort_dicts=True)
    about = "\n".join("# " + line for line in spec["description"].splitlines() if line.strip())
    return (f"# Built in the dashboard ({spec.get('built_from', 'parameters')}).\n{about}\n"
            "from autotrader.custom import CustomStrategy\n\n\n"
            "class Built(CustomStrategy):\n"
            "    spec = " + body.replace("\n", "\n    ") + "\n")


def _unique(name: str) -> str:
    from .config import STAGES, STRATEGY_DIR
    taken = {p.stem for st in STAGES for p in (STRATEGY_DIR / st).glob("*.py")}
    if name not in taken:
        return name
    i = 2
    while f"{name}_{i}" in taken:
        i += 1
    return f"{name}_{i}"


def add(spec: dict) -> dict:
    """Check a spec, write strategies/candidates/<name>.py and log it. Returns {name, file, spec}."""
    from .config import ROOT, STRATEGY_DIR
    out = check(spec)
    out["name"] = _unique(out["name"])
    path = STRATEGY_DIR / "candidates" / f"{out['name']}.py"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(out))
    # the written file must load and behave like the spec
    from .strategy import load_file
    s = load_file(path)
    if not isinstance(s, CustomStrategy):
        path.unlink()
        raise SpecError("internal error: the written file did not load")
    log = ROOT / "research" / "log.jsonl"
    with log.open("a") as f:
        f.write(json.dumps({"date": date.today().isoformat(), "name": out["name"], "summary": out["description"],
                            "source": out["source"], "url": "", "status": "queued for testing",
                            "origin": "user"}) + "\n")
    return {"name": out["name"], "file": str(path.relative_to(ROOT)), "spec": out}


def spec_from_text(text: str) -> dict:
    """Pull the JSON spec out of an issue body or file (the first ```json block, or the whole text)."""
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    raw = m.group(1) if m else text.strip()
    try:
        spec = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise SpecError(f"the strategy JSON can't be read: {exc.msg} (line {exc.lineno})") from None
    if not isinstance(spec, dict):
        raise SpecError("the strategy must be a JSON object")
    return spec
