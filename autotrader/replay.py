"""Rebuild the charts of ideas whose full backtest wasn't kept.

Archived rejects (archive.py) keep only their summary numbers, and the MacBook tester (laptop.py) keeps only a
verdict and a few numbers, so most of the ~200k tested ideas open on the dashboard without an equity curve.
Every one of them still has its recipe (rule, markets, settings, overlays), and backtests are deterministic, so
this re-runs the same backtest -> Monte Carlo -> black-day on real data and keeps a compact copy of the charts in
state/replays/<UTC time>.jsonl.gz. The dashboard build (network_all.write_details, dashboard_data.write_details)
merges those copies into each idea's detail file, which the page only loads when the idea is opened.

Display only: a replay never changes a verdict, the backlog, the trial count or any stage.
Who asks for one: Jaylen from the dashboard ("Re-run its full backtest" -> GitHub issue "[backtest] <name>"),
and replay.yml every day for the best ideas that have no charts yet (`replay:` in config/settings.yaml).
"""
from __future__ import annotations

import gzip
import json
import math
import re
import time
from pathlib import Path

from .config import STATE_DIR, settings

REPLAY_DIR = STATE_DIR / "replays"
NAME_RE = re.compile(r"^[A-Za-z0-9_\-]{1,120}$")


def cfg() -> dict:
    return {"auto_per_run": 300, "max_kept": 4000, "points": 260, "minutes": 20, **settings().get("replay", {})}


# ------------------------------------------------------------------ stored replays
def _files() -> list[Path]:
    return sorted(REPLAY_DIR.glob("*.jsonl.gz"))


def load_all(folder: Path | None = None) -> dict[str, dict]:
    """name -> compact replay (newest file wins)."""
    out: dict[str, dict] = {}
    for f in sorted((folder or REPLAY_DIR).glob("*.jsonl.gz")):
        try:
            with gzip.open(f, "rt", encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if line:
                        try:
                            d = json.loads(line)
                        except ValueError:
                            continue
                        if d.get("name"):
                            out[d["name"]] = d
        except (OSError, EOFError) as exc:   # a half-written file must not break the dashboard
            print(f"[replay] skipped {f.name}: {exc}")
    return out


def merge(detail: dict, rp: dict) -> dict:
    """Put a replay's charts into a dashboard detail entry (verdicts and stage stay as they were)."""
    for k in ("equity", "yearly", "monte_carlo", "black_day", "regime_perf", "trades_recent"):
        if rp.get(k):
            detail[k] = rp[k]
    bt = dict(detail.get("backtest") or {})
    for k, v in (rp.get("stats") or {}).items():
        bt.setdefault(k, v)
    detail["backtest"] = bt
    if rp.get("market") and not detail.get("market"):
        detail["market"] = rp["market"]
    meta = dict(detail.get("meta") or {})
    meta["replayed"] = rp.get("replayed_at")
    detail["meta"] = meta
    return detail


# ------------------------------------------------------------------ recipes
def _gz_rows(folder: Path):
    for f in sorted(folder.glob("*.jsonl.gz")):
        try:
            with gzip.open(f, "rt", encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if line:
                        try:
                            yield json.loads(line)
                        except ValueError:
                            continue
        except (OSError, EOFError):
            continue


def recipes(state_dir: Path = STATE_DIR, entries: list[dict] | None = None) -> dict[str, dict]:
    """name -> backlog-style entry (family, symbols, params, ...) from the backlog, the archive and the MacBook."""
    if entries is None:
        from . import backlog
        entries = backlog.load()
    out = {e["name"]: e for e in entries if e.get("name") and e.get("family")}
    for d in _gz_rows(state_dir / "archive"):
        e = d.get("entry") or {}
        if d.get("name") and e.get("family"):
            out.setdefault(d["name"], {**e, "name": d["name"]})
    for d in _gz_rows(state_dir / "laptop" / "batches"):
        idea = d.get("idea") or {}
        if d.get("name") and idea.get("family"):
            out.setdefault(d["name"], {**idea, "name": d["name"]})
    return out


def entry_for(name: str, book: dict[str, dict], depth: int = 0) -> dict | None:
    """A runnable entry. MacBook blends only kept their parents' names: rebuild the parts from those."""
    e = book.get(name)
    if not e or depth > 3:
        return None
    e = dict(e)
    if e["family"] == "blend" and not (e.get("params") or {}).get("parts"):
        parts = []
        for p in e.get("parents") or []:
            pe = entry_for(p, book, depth + 1)
            if pe is None:
                return None
            parts.append({k: pe.get(k) for k in ("family", "symbols", "params", "overlays", "trade_symbols")})
        if not parts:
            return None
        e["params"] = {"parts": parts, "risk_parity": bool(e.get("risk_parity", (e.get("params") or {}).get("risk_parity")))}
        e["symbols"] = list(dict.fromkeys(s for x in parts for s in x["symbols"]))
        e["trade_symbols"] = list(dict.fromkeys(s for x in parts for s in (x.get("trade_symbols") or x["symbols"])))
    if not e.get("symbols"):
        return None
    return e


# ------------------------------------------------------------------ compact copy of a full result
def _num(x, n):
    return round(x, n) if isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) else None


def compact(full: dict, points: int | None = None) -> dict:
    points = points or cfg()["points"]
    eq = full.get("equity") or {}
    n = len(eq.get("values") or [])
    step = max(1, math.ceil(n / points)) if n else 1
    pick = lambda xs: (xs[::step] + ([xs[-1]] if xs and (len(xs) - 1) % step else [])) if xs else xs  # noqa: E731
    mc = dict(full.get("monte_carlo") or {})
    if isinstance(mc.get("fan"), dict):
        fan = mc["fan"]
        fs = max(1, math.ceil(len(next(iter(fan.values()), [])) / points)) if fan else 1
        mc["fan"] = {k: (v[::fs] if isinstance(v, list) else v) for k, v in fan.items()}
    return {"name": full["name"], "replayed_at": full.get("tested_at"),
            "stats": {k: _num(v, 4) if isinstance(v, float) else v for k, v in (full.get("stats") or {}).items()},
            "market": full.get("market"),
            "equity": {k: pick(eq.get(k) or []) for k in ("dates", "values", "benchmark", "drawdown") if eq.get(k)},
            "yearly": full.get("yearly") or {}, "monte_carlo": mc, "black_day": full.get("black_day") or {},
            "regime_perf": full.get("regime_perf") or {}, "trades_recent": (full.get("trades_recent") or [])[-10:]}


# ------------------------------------------------------------------ what to run
def parse_names(text: str) -> list[str]:
    """Names from an issue title/body or a workflow input ("[backtest] a, b" / one per line)."""
    text = re.sub(r"^\s*\[backtest\]", "", text or "", flags=re.I)
    out = []
    for tok in re.split(r"[\s,;]+", text):
        tok = tok.strip().strip("`*")
        if tok and NAME_RE.match(tok) and tok not in out:
            out.append(tok)
    return out[:50]


def pick_auto(n: int, done: set[str], have_curves: set[str] | None = None) -> list[str]:
    """The best-Sharpe ideas that open without charts (archived or MacBook-only) and have no replay yet."""
    from . import network_all
    rows = network_all.collect(None, None)
    have_curves = have_curves or set()
    cand = [(x["sharpe"], name) for name, x in rows.items()
            if x["src"] in ("archive", "laptop") and name not in done and name not in have_curves
            and x.get("sharpe") is not None and x.get("tf", "1d") == "1d"]
    cand.sort(key=lambda t: (-t[0], t[1]))
    return [name for _, name in cand[:n]]


# ------------------------------------------------------------------ run
def run(names: list[str] | None = None, auto: int = 0, minutes: float | None = None) -> dict:
    """Re-run the named ideas (first) and up to `auto` of the best ones without charts. Writes one new
    state/replays file. Returns {"done": [...], "missing": [...], "failed": {name: error}}."""
    c = cfg()
    deadline = time.time() + 60 * (minutes or c["minutes"])
    done_before = load_all()
    names = [n for n in (names or []) if NAME_RE.match(n)]
    if auto and len(done_before) < c["max_kept"]:
        extra = pick_auto(min(auto, c["max_kept"] - len(done_before)), set(done_before) | set(names))
    else:
        extra = []
    book = recipes()
    todo, missing = [], []
    for n in names + extra:
        e = entry_for(n, book)
        (todo if e else missing).append(e or n)
    out = {"done": [], "missing": missing, "failed": {}, "requested": names}
    if not todo:
        return out
    from .laptop import _load_data
    from . import backlog
    from .pipeline import test_strategy
    daily = [e for e in todo if not backlog.is_intraday_entry(e)]
    data, regimes = _load_data(daily or todo)
    rows = []
    for e in todo:
        if time.time() > deadline and e["name"] not in names:
            break
        full: dict = {}
        try:
            test_strategy(backlog.make_strategy(e), data, regimes, save=False, keep=full)
        except Exception as exc:  # noqa: BLE001  one broken idea must not stop the rest
            out["failed"][e["name"]] = str(exc)[:200]
            continue
        rows.append(compact(full, c["points"]))
        out["done"].append(e["name"])
    if rows:
        from . import state
        REPLAY_DIR.mkdir(parents=True, exist_ok=True)
        f = REPLAY_DIR / (state.now().replace(":", "").replace("-", "")[:15] + ".jsonl.gz")
        with gzip.open(f, "wt", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps(r, separators=(",", ":"), default=str) + "\n")
        out["file"] = f.name
    return out
