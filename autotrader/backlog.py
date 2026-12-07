"""The research backlog: a queue of strategy ideas the pipeline tests on its own.

research/backlog.jsonl holds one idea per line (see research/backlog_seed.py). Each pipeline run
calls `fill()`, which turns the next queued ideas into files in strategies/candidates/ (so they
go through exactly the same backtest -> Monte Carlo -> black-day battery as hand-written ideas),
logs them in research/log.jsonl, and `sync()` copies verdicts back into the backlog.
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from .config import ROOT, STRATEGY_DIR, settings

FILE = ROOT / "research" / "backlog.jsonl"
LOG = ROOT / "research" / "log.jsonl"


def load() -> list[dict]:
    if not FILE.exists():
        return []
    return [json.loads(x) for x in FILE.read_text().splitlines() if x.strip()]


def save(entries: list[dict]) -> None:
    FILE.write_text("".join(json.dumps(e) + "\n" for e in entries))


def make_strategy(e: dict):
    """Instantiate a backlog idea directly (used by tests and by the candidate files)."""
    from .families import BacklogStrategy

    cls = type("Idea", (BacklogStrategy,), {
        "family": e["family"], "backlog_id": e.get("id", 0), "symbols": list(e["symbols"]),
        "trade_symbols": list(e.get("trade_symbols") or []), "params": dict(e.get("params") or {}),
        "overlays": list(e.get("overlays") or []), "description": e.get("summary", ""),
        "source": f"{e.get('source', '')} {e.get('url', '')}".strip()})
    s = cls()
    s.name = e["name"]
    return s


def candidate_source(e: dict) -> str:
    """A small, readable candidate file for one backlog idea."""
    j = lambda x: json.dumps(x)  # noqa: E731  JSON literals are valid Python here (no true/false/null)
    return (
        f'"""Backlog idea #{e["id"]} ({e["family"]}). Generated from research/backlog.jsonl.\n\n'
        f'{e["summary"]}\nWhy it might work: {e.get("why", "")}.\n"""\n'
        "from autotrader.families import BacklogStrategy\n\n\n"
        "class Idea(BacklogStrategy):\n"
        f"    backlog_id = {e['id']}\n"
        f"    family = {j(e['family'])}\n"
        f"    description = {j(e['summary'])}\n"
        f"    source = {j((e.get('source', '') + ' ' + e.get('url', '')).strip())}\n"
        f"    symbols = {j(e['symbols'])}\n"
        f"    trade_symbols = {j(e.get('trade_symbols') or [])}\n"
        f"    params = {_pyrepr(e.get('params') or {})}\n"
        f"    overlays = {_pyrepr(e.get('overlays') or [])}\n"
    )


def _pyrepr(x) -> str:
    return repr(x)


def _candidates_from_backlog(names: set[str]) -> list[str]:
    return [p.stem for p in (STRATEGY_DIR / "candidates").glob("*.py") if p.stem in names]


def fill(n: int | None = None) -> list[str]:
    """Top up strategies/candidates/ with queued backlog ideas so `n` backlog ideas are waiting."""
    entries = load()
    if not entries:
        return []
    n = n if n is not None else settings().get("research_queue", {}).get("batch_size", 40)
    names = {e["name"] for e in entries}
    waiting = len(_candidates_from_backlog(names))
    room = max(0, n - waiting)
    added = []
    today = date.today().isoformat()
    with LOG.open("a") as log:
        for e in entries:
            if room <= 0:
                break
            if e.get("status") != "queued":
                continue
            path = STRATEGY_DIR / "candidates" / f"{e['name']}.py"
            if any((STRATEGY_DIR / st / f"{e['name']}.py").exists() for st in ("forward_test", "approved", "rejected")):
                e["status"] = "duplicate name, skipped"
                continue
            path.write_text(candidate_source(e))
            e["status"] = "testing"
            e["queued_at"] = today
            log.write(json.dumps({"date": today, "name": e["name"], "summary": e["summary"],
                                  "source": e.get("source", ""), "url": e.get("url", ""),
                                  "status": "queued for testing", "backlog_id": e["id"],
                                  "family": e["family"]}) + "\n")
            added.append(e["name"])
            room -= 1
    save(entries)
    return added


def sync(pipe: dict) -> dict:
    """Copy pipeline verdicts back into the backlog. Returns counts by status."""
    entries = load()
    if not entries:
        return {}
    recs = pipe.get("strategies", {})
    for e in entries:
        r = recs.get(e["name"])
        if not r or "backtest" not in r:
            continue
        bt = r.get("backtest", {})
        e["status"] = {"rejected": "rejected", "forward_test": "forward testing", "approved": "approved"}.get(
            r.get("stage"), "passed tests, waiting for a slot" if r.get("status", "").startswith("passed") else e["status"])
        e["result"] = {"sharpe": round(bt.get("sharpe", 0), 2), "max_drawdown": round(bt.get("max_drawdown", 0), 3),
                       "trades": bt.get("trades"), "tests": r.get("tests"), "dsr": r.get("dsr"),
                       "tested_at": r.get("tested_at")}
    save(entries)
    counts: dict[str, int] = {}
    for e in entries:
        counts[e["status"]] = counts.get(e["status"], 0) + 1
    return counts
