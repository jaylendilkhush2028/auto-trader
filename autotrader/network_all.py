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


def collect(net: dict | None = None, entries: list[dict] | None = None,
            state_dir: Path = STATE_DIR) -> dict[str, dict]:
    """name -> {kind, family, sharpe, dd, src, st, tf}. Later sources never overwrite earlier ones."""
    out: dict[str, dict] = {}
    fam = {e["name"]: e for e in (entries or []) if e.get("name")}

    for n in (net or {}).get("nodes") or []:
        if n.get("sharpe") is None:          # queued, not tested yet
            continue
        st = 2 if n.get("stage") in ("forward_test", "approved") else 1 if n.get("passed") else 0
        e = fam.get(n["id"]) or {}
        out[n["id"]] = {"kind": n.get("kind") or "other", "family": n.get("family") or "", "sharpe": n.get("sharpe"),
                        "dd": n.get("dd"), "src": "live", "st": st, "tf": e.get("timeframe") or "1d"}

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
                          "st": 1 if _passed(tests) else 0, "tf": e.get("timeframe") or "1d"}
    out.update(archived)

    for d in _rows_gz(state_dir / "laptop" / "batches"):
        name = d.get("name")
        if not name or name in out:
            continue
        res = d.get("result") or {}
        if res.get("sharpe") is None:
            continue
        family = (d.get("idea") or {}).get("family") or (fam.get(name) or {}).get("family")
        out[name] = {"kind": _kind(name, family), "family": family or "", "sharpe": res.get("sharpe"),
                     "dd": res.get("max_drawdown"), "src": "laptop",
                     "st": 1 if (d.get("passed") or _passed(res.get("tests"))) else 0, "tf": "1d"}
    return out


def table(rows: dict[str, dict], generated: str = "") -> dict:
    """Column arrays, best Sharpe first; text columns become indexes into small lookup lists."""
    names = sorted(rows, key=lambda n: (-(rows[n]["sharpe"] or -99), n))
    look: dict[str, list] = {"kind": [], "family": [], "src": list(SOURCES), "tf": []}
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

    cols = {"name": [], "kind": [], "family": [], "sharpe": [], "dd": [], "src": [], "st": [], "tf": []}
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
    counts = {s: 0 for s in SOURCES}
    for x in rows.values():
        counts[x["src"]] += 1
    return {"generated": generated, "total": len(names), "by_source": counts, "lookup": look, "cols": cols,
            "note": "Sharpe is stored x100 and drawdown x1000."}


def build(net: dict | None = None, generated: str = "") -> dict:
    try:
        from . import backlog
        entries = backlog.load()
    except Exception:  # noqa: BLE001
        entries = []
    return table(collect(net, entries), generated)
