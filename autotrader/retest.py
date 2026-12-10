"""Re-test ideas whose saved numbers came from a bug that has since been fixed.

Each entry in FIXES names a rule, the ideas it affected and the time the fix went in. On the next pipeline run
(once per fix, remembered in pipeline.json["retests"]) every affected idea tested before that time goes back to
the front of the queue with its old numbers removed, live or archived, so the dashboard, the Obsidian vault,
autogen templates and evolution parents stop using them.

momentum_last_lookahead (2026-12-09): with hold_minutes longer than the time left after the first interval
(hold > 390 - first_minutes), the hold window started before the first interval had closed, so the rule traded
the morning in the direction of a noon move it couldn't know yet. Fixed in intraday_rules.momentum_last on
2026-12-09 ~15:30 UTC; ideas tested before then showed Sharpe up to 7 and 517%/yr (auto46905). On random
prices the old code makes Sharpe ~7, the fixed code ~-1.
"""
from __future__ import annotations

import gzip
import json

from . import backlog, state
from .config import STATE_DIR, STRATEGY_DIR


def _long_hold(e: dict) -> bool:
    p = e.get("params") or {}
    return p.get("hold_minutes", 30) > 390 - p.get("first_minutes", 30)


FIXES = {
    "momentum_last_lookahead": {"rule": "momentum_last", "match": _long_hold, "fixed_at": "2026-12-09T16:00:00Z",
                                "why": "re-test: the 2026-12-09 numbers came from a look-ahead bug in a long "
                                       "momentum_last hold window (fixed); old result removed"},
}


def _affected(e: dict, fix: dict) -> bool:
    t = ((e.get("result") or {}).get("tested_at")) or ""
    return e.get("rule") == fix["rule"] and fix["match"](e) and bool(t) and t < fix["fixed_at"]


def _reset(e: dict, fix: dict) -> dict:
    e = {k: v for k, v in e.items() if k not in ("result", "queued_at")}
    e.update({"status": "queued", "priority": 0, "retest": fix["why"]})
    return e


def run(pipe: dict) -> dict:
    """Queue every idea hit by a fixed bug for a fresh test. Returns counts per fix done this run."""
    done = pipe.setdefault("retests", {})
    out = {}
    for key, fix in FIXES.items():
        if key in done:
            continue
        entries = backlog.load()
        live = {e["name"] for e in entries}
        n_live = 0
        for i, e in enumerate(entries):
            if e.get("status") == "rejected" and _affected(e, fix):
                entries[i] = _reset(e, fix)
                n_live += 1
                _drop_live_copies(pipe, e["name"])
        n_arch = 0
        day = fix["fixed_at"][:10].replace("-", "")
        for f in sorted((STATE_DIR / "archive").glob("*.jsonl.gz")):
            if f.name[:8] > day:            # archive files are named by UTC time: later ones hold only new tests
                continue
            with gzip.open(f, "rt", encoding="utf-8") as fh:
                for line in fh:
                    d = json.loads(line)
                    e = d.get("entry") or {}
                    if e.get("name") and e["name"] not in live and _affected(e, fix):
                        entries.append(_reset(e, fix))
                        live.add(e["name"])
                        n_arch += 1
        backlog.save(entries)
        done[key] = {"at": state.now(), "live": n_live, "archived": n_arch}
        out[key] = done[key]
        print(f"[retest] {key}: {n_live} live + {n_arch} archived ideas queued again")
    return out


def _drop_live_copies(pipe: dict, name: str) -> None:
    pipe.get("strategies", {}).pop(name, None)
    for p in (STATE_DIR / "results" / f"{name}.json", STRATEGY_DIR / "rejected" / f"{name}.py"):
        if p.exists():
            p.unlink()

