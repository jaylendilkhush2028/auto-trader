"""Keep the repo's live files small while thousands of ideas are tested every day.

At ~2,000 ideas per run, keeping every rejected idea in state/pipeline.json, state/results/,
strategies/rejected/ and research/backlog.jsonl would push pipeline.json past GitHub's 100 MB file limit
within days and slow every run (each strategy file is imported on every run). So at the end of each run,
rejected backlog ideas that are not worth looking at again are moved into one immutable, compressed file
per run: state/archive/<UTC time>.jsonl.gz, one line per idea with its backlog entry, its pipeline record and
a slim copy of its results (numbers, yearly returns, Monte Carlo and crash-day summaries; no curves).

Kept live (not archived): anything that passed, forward tested or was pulled; the best `keep_notable` rejects
that beat SPY or have Sharpe >= 0.6 (parents for evolution, blends and the network map); and the best
`keep_per_bucket` rejects of each third of the testing mix (templates for autogen).

What stays exact: research/backlog_archive.tsv lists every archived idea (id, name, signature, file), so no idea
is ever queued twice, and pipeline.json["archive"] keeps the count and Sharpe sums so the deflated-Sharpe trial
count still includes every idea ever tested.
"""
from __future__ import annotations

import gzip
import json
import math
from datetime import datetime, timezone

from . import backlog, state
from .config import ROOT, STATE_DIR, STRATEGY_DIR, settings

ARCHIVE_DIR = STATE_DIR / "archive"
INDEX = ROOT / "research" / "backlog_archive.tsv"


def _cfg(pipe: dict | None = None) -> dict:
    from .storage import archive_overrides  # tight mode (storage >= 90% full) keeps fewer live rejects
    return {"keep_notable": 3000, "keep_per_bucket": 300, **settings().get("archive", {}),
            **(archive_overrides(pipe) if pipe else {})}


def _score(e: dict) -> float:
    r = e.get("result") or {}
    x = r.get("excess_cagr")
    return (r.get("sharpe") or 0.0) + (5 * x if x is not None else -1.0)


def _notable(e: dict) -> bool:
    r = e.get("result") or {}
    return (r.get("sharpe") or 0) >= 0.6 or ((r.get("tests") or {}).get("market") is True)


def _slim_result(res: dict) -> dict:
    mc = res.get("monte_carlo") or {}
    bd = res.get("black_day") or {}
    return {"stats": res.get("stats"), "market": res.get("market"), "yearly": res.get("yearly"),
            "regime_perf": res.get("regime_perf"),
            "monte_carlo": {k: v for k, v in mc.items() if k != "fan"},
            "black_day": {k: bd.get(k) for k in ("passed", "reasons", "events_covered") if k in bd},
            "tested_at": res.get("tested_at")}


def index_rows() -> list[list[str]]:
    if not INDEX.exists():
        return []
    return [line.split("\t") for line in INDEX.read_text().splitlines() if line.strip()]


def archived_names() -> set[str]:
    return {r[1] for r in index_rows() if len(r) > 1}


def archived_signatures() -> set[str]:
    return {r[2] for r in index_rows() if len(r) > 2}


def max_archived_id() -> int:
    return max((int(r[0]) for r in index_rows() if r and r[0].isdigit()), default=0)


LOG_ARCHIVE_DIR = ROOT / "research" / "log_archive"
ROTATED_LOGS = [ROOT / "research" / "log.jsonl"]


def rotate_logs(max_mb: float | None = None, keep_lines: int | None = None) -> dict:
    """Keep append-only research logs under GitHub's 100 MB file limit.

    On 2026-12-11 research/log.jsonl reached 99 MiB and every pipeline push was refused (GH001), so a run's
    results were lost. When a log passes `archive.log_max_mb`, every line but the newest `archive.log_keep_lines`
    moves into research/log_archive/<UTC time>-<log name>.jsonl.gz (immutable, nothing is deleted). Readers only
    use the newest lines (dashboard: last 100); duplicate checks use the backlog + backlog_archive.tsv, not this log.
    """
    cfg = settings().get("archive", {})
    max_mb = cfg.get("log_max_mb", 40) if max_mb is None else max_mb
    keep_lines = cfg.get("log_keep_lines", 5000) if keep_lines is None else keep_lines
    out = {}
    for path in ROTATED_LOGS:
        if not path.exists() or path.stat().st_size <= max_mb * 1024 * 1024:
            continue
        lines = path.read_text().splitlines(keepends=True)
        old, new = lines[:-keep_lines] if keep_lines else lines, lines[-keep_lines:] if keep_lines else []
        if not old:
            continue
        LOG_ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        dest = LOG_ARCHIVE_DIR / f"{stamp}-{path.stem}.jsonl.gz"
        with gzip.open(dest, "wt") as fh:
            fh.writelines(old)
        path.write_text("".join(new))
        out[path.name] = {"moved": len(old), "kept": len(new), "file": str(dest.relative_to(ROOT))}
    return out


def run(pipe: dict) -> dict:
    """Archive rejected backlog ideas that are not worth keeping live. Returns what was archived."""
    from .evolve import signature
    cfg = _cfg(pipe)
    entries = backlog.load()
    recs = pipe.get("strategies", {})

    def archivable(e):
        r = recs.get(e["name"], {})
        return (e.get("status") == "rejected" and r.get("stage", "rejected") == "rejected" and not r.get("forward")
                and not (STRATEGY_DIR / "forward_test" / f"{e['name']}.py").exists()
                and not (STRATEGY_DIR / "approved" / f"{e['name']}.py").exists())

    pool = [e for e in entries if archivable(e)]
    keep = {e["name"] for e in sorted((e for e in pool if _notable(e)), key=_score, reverse=True)[:cfg["keep_notable"]]}
    for b in ("daily", "hourly", "minute"):
        keep |= {e["name"] for e in sorted((e for e in pool if backlog.bucket(e) == b), key=_score,
                                           reverse=True)[:cfg["keep_per_bucket"]]}
    out = [e for e in pool if e["name"] not in keep]
    summary = pipe.setdefault("archive", {"count": 0, "sr_sum": 0.0, "sr_sumsq": 0.0, "files": 0, "by_bucket": {}})
    if not out:
        return {"archived": 0, "file": None}
    ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = ARCHIVE_DIR / f"{ts}.jsonl.gz"
    rows = []
    with gzip.open(path, "wt", encoding="utf-8") as fh:
        for e in out:
            rec = recs.get(e["name"], {})
            res = state.read_result(e["name"])
            fh.write(json.dumps({"name": e["name"], "entry": e, "record": rec,
                                 "result": _slim_result(res) if res else None}, default=str) + "\n")
            bt = rec.get("backtest") or {}
            if bt.get("days"):
                sr = (bt.get("sharpe") or 0.0) / math.sqrt(252)
                if math.isfinite(sr):
                    summary["count"] += 1
                    summary["sr_sum"] += sr
                    summary["sr_sumsq"] += sr * sr
            b = backlog.bucket(e)
            summary["by_bucket"][b] = summary["by_bucket"].get(b, 0) + 1
            rows.append(f"{e.get('id', 0)}\t{e['name']}\t{signature(e)}\t{path.name}\n")
    # the archive file is written and closed: now remove the live copies
    names = {e["name"] for e in out}
    for n in names:
        recs.pop(n, None)
        for p in (STATE_DIR / "results" / f"{n}.json", STRATEGY_DIR / "rejected" / f"{n}.py"):
            if p.exists():
                p.unlink()
    with INDEX.open("a") as fh:
        fh.writelines(rows)
    backlog.save([e for e in entries if e["name"] not in names])
    summary["files"] = summary.get("files", 0) + 1
    summary["last_file"] = str(path.relative_to(ROOT))
    return {"archived": len(out), "file": str(path.relative_to(ROOT))}


def read(name: str) -> dict | None:
    """Look up one archived idea (entry, record, slim result) by name. An idea archived twice (re-tested after a
    bug fix, autotrader/retest.py) returns its newest copy."""
    for r in reversed(index_rows()):
        if len(r) > 3 and r[1] == name:
            with gzip.open(ARCHIVE_DIR / r[3], "rt", encoding="utf-8") as fh:
                for line in fh:
                    d = json.loads(line)
                    if d["name"] == name:
                        return d
    return None
