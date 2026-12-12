"""Every tested idea as one compact table for the dashboard map's "Everything tested" view.

The normal map (network.py) only has the ideas that still carry a full record in state/pipeline.json (a few
thousand). Most tests live elsewhere once they are done:
  - state/archive/*.jsonl.gz: rejects moved out of the live files by archive.py (entry + record + slim result),
  - state/laptop/batches/*.jsonl.gz: everything the MacBook tester ran (name, idea, verdict, summary numbers).
This module reads all three sources and writes one column table (dist/site/network_all.json), which app.js loads
only when the person opens that view. Nothing here feeds back into testing; it is display only.

Duplicates keep the newest, fullest copy: live record first, then the archive (latest file wins), then the laptop.
"""
from __future__ import annotations

import gzip
import json
from pathlib import Path

from .config import STATE_DIR
from .universes import KIND

SOURCES = ["live", "archive", "laptop"]
# st codes: 0 rejected, 1 passed every test, 2 forward testing / approved
TESTS = ("backtest", "monte_carlo", "black_day")


_GUESS = [  # newer rule families that universes.KIND doesn't list yet, grouped by what their names say
    ("intraday", ("intraday_",), ()),
    ("model", (), ("model", "hmm", "markov", "bayes", "kalman", "learn", "ou_", "_ou", "tree", "forest", "logit", "mlp")),
    ("regime", (), ("regime", "switch", "vrp")),
    ("pattern", (), ("pattern", "harmonic", "fib", "ict", "vsa", "wyckoff", "smt", "liquidity", "profile", "zone",
                     "candle", "breakout", "flag", "wedge", "triangle", "pivot", "gap", "inside", "outside")),
    ("mr", (), ("revers", "osc", "rsi", "stoch", "bollinger", "williams", "cci", "dip", "band")),
    ("trend", (), ("trend", "ma_", "sar", "atr", "momentum", "cross", "adx", "channel", "donchian", "keltner")),
]


def _kind(name: str, family: str | None) -> str:
    if not family:
        return "ml" if name.startswith("ml_") else "other"
    if family == "blend":
        return "blend"
    if family in KIND:
        return KIND[family]
    for kind, starts, parts in _GUESS:
        if family.startswith(starts or ("\0",)) or any(p in family for p in parts):
            return kind
    return "other"


def _passed(tests: dict | None) -> bool:
    return bool(tests) and all(tests.get(k) for k in TESTS)


def _rows_gz(folder: Path):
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
        except (OSError, EOFError) as exc:  # a half-written file must not break the dashboard
            print(f"[network_all] skipped {f.name}: {exc}")


def _grp(family: str | None, symbols) -> str:
    """Ideas that use the same rule on the same markets are variations of one base idea."""
    syms = ",".join(sorted(str(x) for x in symbols)) if isinstance(symbols, (list, tuple)) else str(symbols or "")
    return f"{family or ''}|{syms}"


def _grp_of(e: dict, family: str | None) -> str:
    if family == "blend" and not e.get("symbols"):   # blends carry no markets: group them by what they came from
        return f"blend|{e.get('parent') or e.get('partner') or e.get('name') or ''}"
    return _grp(family, e.get("symbols"))


def _links(e: dict) -> dict:
    return {"parent": e.get("parent") or None, "partner": e.get("partner") or None}


def _mk(mk: dict | None) -> dict | None:
    if not mk:
        return None
    if "available" in mk and not mk.get("available"):
        return None
    out = {k: mk.get(k) for k in ("benchmark", "total_return", "bench_total_return", "excess_total_return", "cagr",
                                  "bench_cagr", "excess_cagr", "beats", "start", "end") if mk.get(k) is not None}
    return out or None


def _meta(e: dict, family: str | None, where: str) -> dict:
    syms = e.get("symbols")
    desc = e.get("summary") or e.get("core_idea") or (
        f"{(family or 'rule').replace('_', ' ')} on {', '.join(syms) if isinstance(syms, list) else syms or 'its markets'}")
    m = {"description": desc, "family": family, "symbols": syms if isinstance(syms, list) else None,
         "timeframe": e.get("timeframe"), "params": e.get("params") or None, "overlays": e.get("overlays") or None,
         "source": e.get("source"), "url": e.get("url"), "parent": e.get("parent"), "partner": e.get("partner"),
         "where": where}
    return {k: v for k, v in m.items() if v not in (None, "", [], {})}


def _failed(tests: dict | None) -> list[str]:
    names = {"backtest": "Failed the backtest (Sharpe, drawdown, trades or history)", "monte_carlo": "Failed Monte Carlo",
             "black_day": "Failed the crash-day test", "market": "Did not beat SPY buy-and-hold"}
    return [names[k] for k in names if tests and tests.get(k) is False]


def _entry(name, stage, status, meta, tests, reasons, bt, mc=None, bd=None, yearly=None, regime=None, market=None,
           dsr=None, luck=False, tested_at=None, history=None) -> dict:
    """Same shape as a dashboard.json strategy, so the page's detail view can open it."""
    return {"name": name, "stage": stage, "status": status, "meta": meta, "tests": tests or {},
            "reasons": reasons or _failed(tests), "backtest": bt or {}, "monte_carlo": mc or {}, "black_day": bd or {},
            "regime_perf": regime or {}, "equity": {}, "yearly": yearly or {}, "trades_recent": [], "forward": None,
            "live": None, "live_history": [], "history": (history or [])[-20:], "tested_at": tested_at, "rundown": None,
            "dsr": dsr, "luck_flag": bool(luck), "forward_warning": False, "market": _mk(market)}


def collect(net: dict | None = None, entries: list[dict] | None = None,
            state_dir: Path = STATE_DIR, recs: dict | None = None, keep: bool = False) -> dict[str, dict]:
    """name -> {kind, family, sharpe, dd, src, st, tf, ...}. Later sources never overwrite earlier ones.
    keep=True also builds each idea's detail entry (for the page's detail view) under "detail"."""
    out: dict[str, dict] = {}
    recs = recs or {}
    fam = {e["name"]: e for e in (entries or []) if e.get("name")}

    for n in (net or {}).get("nodes") or []:
        if n.get("sharpe") is None:          # queued, not tested yet
            continue
        st = 2 if n.get("stage") in ("forward_test", "approved") else 1 if n.get("passed") else 0
        e = fam.get(n["id"]) or {}
        out[n["id"]] = {"kind": n.get("kind") or "other", "family": n.get("family") or "", "sharpe": n.get("sharpe"),
                        "dd": n.get("dd"), "src": "live", "st": st, "tf": e.get("timeframe") or "1d",
                        "grp": _grp_of({**e, "name": n["id"]}, n.get("family") or e.get("family")), **_links(e)}
        if keep:
            rec, res = recs.get(n["id"]) or {}, e.get("result") or {}
            tests = rec.get("tests") or res.get("tests") or {}
            out[n["id"]]["detail"] = _entry(
                n["id"], rec.get("stage") or n.get("stage") or "rejected", rec.get("status") or e.get("status") or "tested",
                _meta(e or {"family": n.get("family")}, n.get("family") or e.get("family"), "pipeline"), tests,
                rec.get("reasons"), rec.get("backtest") or {k: res.get(k) for k in ("sharpe", "max_drawdown", "cagr", "trades") if res.get(k) is not None},
                rec.get("monte_carlo"), rec.get("black_day"), None, None, rec.get("market") or ({"excess_cagr": res["excess_cagr"]} if res.get("excess_cagr") is not None else None),
                rec.get("dsr", res.get("dsr")), rec.get("luck_flag"), rec.get("tested_at") or res.get("tested_at"), rec.get("history"))

    archived: dict[str, dict] = {}
    for d in _rows_gz(state_dir / "archive"):
        name = d.get("name")
        if not name or name in out:
            continue
        e, rec = d.get("entry") or {}, d.get("record") or {}
        bt = rec.get("backtest") or e.get("result") or {}
        tests = rec.get("tests") or (e.get("result") or {}).get("tests")
        if bt.get("sharpe") is None:
            continue
        archived[name] = {"kind": _kind(name, e.get("family")), "family": e.get("family") or "",
                          "sharpe": bt.get("sharpe"), "dd": bt.get("max_drawdown"), "src": "archive",
                          "st": 1 if _passed(tests) else 0, "tf": e.get("timeframe") or "1d",
                          "grp": _grp_of({**e, "name": name}, e.get("family")), **_links(e)}
        if keep:
            res = d.get("result") or {}
            archived[name]["detail"] = _entry(
                name, rec.get("stage") or "rejected", rec.get("status") or "rejected (archived)",
                _meta(e, e.get("family"), "archive"), tests, rec.get("reasons"), res.get("stats") or bt,
                res.get("monte_carlo") or rec.get("monte_carlo"), res.get("black_day") or rec.get("black_day"),
                res.get("yearly"), res.get("regime_perf"), rec.get("market") or res.get("market"),
                rec.get("dsr"), rec.get("luck_flag"), rec.get("tested_at") or res.get("tested_at"), rec.get("history"))
    out.update(archived)

    for d in _rows_gz(state_dir / "laptop" / "batches"):
        name = d.get("name")
        if not name or name in out:
            continue
        res = d.get("result") or {}
        if res.get("sharpe") is None:
            continue
        idea = d.get("idea") or fam.get(name) or {}
        family = idea.get("family")
        out[name] = {"kind": _kind(name, family), "family": family or "", "sharpe": res.get("sharpe"),
                     "dd": res.get("max_drawdown"), "src": "laptop",
                     "st": 1 if (d.get("passed") or _passed(res.get("tests"))) else 0, "tf": "1d",
                     "grp": _grp_of({**idea, "name": name}, family), **_links(idea)}
        if keep:
            ok = out[name]["st"]
            out[name]["detail"] = _entry(
                name, "rejected" if not ok else "candidates",
                "passed on the MacBook; re-tested in the cloud next" if ok else "rejected on the MacBook",
                _meta(idea, family, "laptop"), res.get("tests"), None,
                {k: res.get(k) for k in ("sharpe", "max_drawdown", "cagr", "trades") if res.get(k) is not None},
                market={"excess_cagr": res["excess_cagr"]} if res.get("excess_cagr") is not None else None,
                dsr=res.get("dsr"), tested_at=res.get("tested_at"))
    return out


def table(rows: dict[str, dict], generated: str = "") -> dict:
    """Column arrays, best Sharpe first; text columns become indexes into small lookup lists."""
    names = sorted(rows, key=lambda n: (-(rows[n]["sharpe"] or -99), n))
    look: dict[str, list] = {"kind": [], "family": [], "src": list(SOURCES), "tf": [], "shard": []}
    pos: dict[str, dict] = {k: {v: i for i, v in enumerate(vs)} for k, vs in look.items()}

    def ix(col, v):
        if v not in pos[col]:
            pos[col][v] = len(look[col])
            look[col].append(v)
        return pos[col][v]

    def r(v, m):
        try:
            return int(round(float(v) * m))
        except (TypeError, ValueError):
            return None

    cols = {"name": [], "kind": [], "family": [], "sharpe": [], "dd": [], "src": [], "st": [], "tf": [], "g": [], "p": [], "b": [], "d": []}
    at = {n: i for i, n in enumerate(names)}
    gid: dict[str, int] = {}
    for n in names:
        x = rows[n]
        cols["name"].append(n)
        cols["kind"].append(ix("kind", x["kind"]))
        cols["family"].append(ix("family", x["family"]))
        cols["sharpe"].append(r(x["sharpe"], 100))       # Sharpe x 100
        cols["dd"].append(r(x["dd"], 1000))              # drawdown x 1000
        cols["src"].append(ix("src", x["src"]))
        cols["st"].append(x["st"])
        cols["tf"].append(ix("tf", x["tf"]))
        cols["g"].append(gid.setdefault(x.get("grp") or n, len(gid)))      # same rule + markets = one group
        cols["p"].append(at.get(x.get("parent"), -1))                        # bred from (row index)
        cols["b"].append(at.get(x.get("partner"), -1))                       # blended with (row index)
        cols["d"].append(ix("shard", x["shard"]) if x.get("shard") else -1)  # details/<shard>.json holds its full entry
    counts = {s: 0 for s in SOURCES}
    for x in rows.values():
        counts[x["src"]] += 1
    return {"generated": generated, "total": len(names), "by_source": counts, "lookup": look, "cols": cols,
            "groups": len(gid),
            "note": "Sharpe is stored x100 and drawdown x1000. g = group (same rule on the same markets), "
                    "p / b = row index of the parent / blend partner (-1 none)."}


PART_BYTES = 20 * 1024 * 1024   # Cloudflare Workers refuses any static asset over 25 MiB


def write(folder: Path, allt: dict, max_bytes: int = PART_BYTES) -> list[str]:
    """Write network_all.json. When the table is bigger than max_bytes, the rows go to network_all-<i>.json parts
    (each {"cols": {...}} with a slice of every column, in order) and network_all.json keeps everything else plus
    "parts": [file names]; app.js loads the parts and joins the columns back. Row indexes (p / b) stay global."""
    for old in folder.glob("network_all-*.json"):
        old.unlink()
    text = json.dumps(allt, separators=(",", ":"))
    if len(text.encode()) <= max_bytes:
        (folder / "network_all.json").write_text(text)
        return []
    cols = allt.get("cols") or {}
    n = len(cols.get("name") or [])
    k = len(text.encode()) // max_bytes + 1
    step = -(-n // k) if n else 1
    parts = []
    for i, a in enumerate(range(0, n, step)):
        part = {"cols": {c: v[a:a + step] for c, v in cols.items()}}
        name = f"network_all-{i}.json"
        (folder / name).write_text(json.dumps(part, separators=(",", ":")))
        parts.append(name)
    head = {key: v for key, v in allt.items() if key != "cols"}
    head["parts"] = parts
    (folder / "network_all.json").write_text(json.dumps(head, separators=(",", ":")))
    return parts


SHARD = {"live": 60, "archive": 60, "laptop": 250}


def write_details(folder: Path, rows: dict[str, dict], skip: set[str]) -> int:
    """details/a<src>-<n>.json ({name: entry}) for every idea the page doesn't already have a detail for.
    Fills rows[name]["shard"]; drops the in-memory entries afterwards."""
    from .dashboard_data import _round_deep
    from . import replay
    folder.mkdir(parents=True, exist_ok=True)
    files = 0
    rp = replay.load_all()   # re-run backtests (replay.py) bring back the charts archived / MacBook ideas lost
    for n, x in rows.items():
        if n in rp and x.get("detail") is not None:
            replay.merge(x["detail"], rp[n])
    for src in SOURCES:
        names = sorted(n for n, x in rows.items() if x["src"] == src and x.get("detail") and n not in skip)
        for i in range(0, len(names), SHARD[src]):
            sid = f"a{src[0]}-{i // SHARD[src]}"
            part = {n: _round_deep(rows[n]["detail"]) for n in names[i:i + SHARD[src]]}
            (folder / f"{sid}.json").write_text(json.dumps(part, separators=(",", ":"), sort_keys=True, default=str))
            for n in part:
                rows[n]["shard"] = sid
            files += 1
    for x in rows.values():
        x.pop("detail", None)
    return files


def build(net: dict | None = None, generated: str = "", details_dir: Path | None = None,
          skip: set[str] | None = None) -> dict:
    try:
        from . import backlog
        entries = backlog.load()
    except Exception:  # noqa: BLE001
        entries = []
    recs = {}
    if details_dir is not None:
        from . import state
        recs = state.read("pipeline.json", {"strategies": {}}).get("strategies", {})
    rows = collect(net, entries, recs=recs, keep=details_dir is not None)
    if details_dir is not None:
        write_details(details_dir, rows, skip or set())
    return table(rows, generated)


def scatter_bins(allt: dict, skip: set[str], nx: int = 120, ny: int = 120, dd_max: float = 0.6,
                 sh_min: float = -1.0, sh_max: float = 2.0) -> dict:
    """Sharpe x drawdown counts for every tested idea the dashboard doesn't already carry (`skip`), so the
    scatter can show all of them without downloading network_all.json. Passes stay as single dots."""
    c = allt.get("cols") or {}
    cells: dict[tuple[int, int], int] = {}
    passed, n = [], 0
    for i, name in enumerate(c.get("name", [])):
        sh, dd = c["sharpe"][i], c["dd"][i]
        if sh is None or dd is None or name in skip:
            continue
        n += 1
        s, d = sh / 100, abs(dd) / 1000
        if c["st"][i]:
            passed.append([name, round(s, 2), round(-d, 3)])
            continue
        xi = min(nx - 1, int(min(d, dd_max) / dd_max * nx))
        yi = min(ny - 1, max(0, int((min(max(s, sh_min), sh_max) - sh_min) / (sh_max - sh_min) * ny)))
        cells[(xi, yi)] = cells.get((xi, yi), 0) + 1
    return {"n": n, "x": nx, "y": ny, "dd_max": dd_max, "sh_min": sh_min, "sh_max": sh_max,
            "cells": [[x, y, k] for (x, y), k in sorted(cells.items())], "passed": passed[:2000]}
