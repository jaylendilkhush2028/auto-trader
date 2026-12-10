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


MINUTE_TFS = ("1m", "5m", "15m")
HOURLY_TFS = ("1h", "30m")


def bucket(e: dict) -> str:
    """Which third of the testing mix an idea belongs to (Jaylen, 2026-12-09): minute, hourly or daily
    (daily also covers weekly and monthly rebalancing)."""
    tf = e.get("timeframe")
    return "minute" if tf in MINUTE_TFS else "hourly" if tf in HOURLY_TFS else "daily"


def is_intraday_entry(e: dict) -> bool:
    return bool(e.get("timeframe"))


def make_strategy(e: dict):
    """Instantiate a backlog idea directly (used by tests and by the candidate files)."""
    if is_intraday_entry(e):
        from .intraday_rules import IntradayRule
        cls = type("Idea", (IntradayRule,), {
            "rule": e["rule"], "symbols": list(e["symbols"]), "timeframe": e["timeframe"],
            "flat_overnight": e.get("flat_overnight", True), "params": dict(e.get("params") or {}),
            "description": e.get("summary", ""), "source": f"{e.get('source', '')} {e.get('url', '')}".strip()})
        s = cls()
        s.name = e["name"]
        return s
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
    if is_intraday_entry(e):
        return (
            f'"""Backlog idea #{e["id"]} ({e["family"]}, {e["timeframe"]} bars). Generated from research/backlog.jsonl.\n\n'
            f'{e["summary"]}\nWhy it might work: {e.get("why", "")}.\n"""\n'
            "from autotrader.intraday_rules import IntradayRule\n\n\n"
            "class Idea(IntradayRule):\n"
            f"    backlog_id = {e['id']}\n"
            f"    rule = {e['rule']!r}\n"
            f"    symbols = {e['symbols']!r}\n"
            f"    timeframe = {e['timeframe']!r}\n"
            f"    flat_overnight = {bool(e.get('flat_overnight', True))!r}\n"
            f"    params = {_pyrepr(e.get('params') or {})}\n"
            f"    description = {e['summary']!r}\n"
            f"    source = {(e.get('source', '') + ' ' + e.get('url', '')).strip()!r}\n"
        )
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
    """Backlog ideas sitting in candidates/ that still need their first test (not passers waiting for a slot)."""
    return [p.stem for p in (STRATEGY_DIR / "candidates").glob("*.py") if p.stem in names]


def fill(n: int | None = None, laptop_on: bool | None = None) -> list[str]:
    """Top up strategies/candidates/ with queued backlog ideas so `n` backlog ideas are waiting."""
    entries = load()
    if not entries:
        return []
    n = n if n is not None else settings().get("research_queue", {}).get("batch_size", 40)
    max_lev = settings().get("research_queue", {}).get("max_etf_leverage", 1)
    names = {e["name"] for e in entries if e.get("status") == "testing"}
    waiting = len(_candidates_from_backlog(names))
    room = max(0, n - waiting)
    added = []
    today = date.today().isoformat()
    # testing mix (Jaylen, 2026-12-09): about a third each of minute, hourly and daily/weekly/monthly ideas;
    # a bucket with too few queued ideas leaves its room to the others
    mix = settings().get("research_queue", {}).get("mix", {"daily": 1, "hourly": 1, "minute": 1})
    # 2-hour sprints (autotrader/sprint.py): ideas held for a later hour are skipped; a new category in its hour
    # gets its share of this batch, the rest of the batch is everything else
    from .sprint import FMT, LAPTOP_PRIORITY, held, laptop_active, now_utc, sharing
    now = now_utc().strftime(FMT)
    # sprint ideas parked for the MacBook tester (priority 5) move up to the front when the laptop hasn't pushed a
    # result in the last hour, so they never sit stranded while it is off (Jaylen turned it off 2026-12-10)
    lap_on = laptop_active() if laptop_on is None else laptop_on

    def prio(e: dict) -> int:
        p = e.get("priority", 2)
        if not lap_on and e.get("origin") == "sprint" and p == LAPTOP_PRIORITY:
            return 1
        return p
    # ideas in their share hour go first (up to share_room), otherwise a low-priority new category never reaches
    # the batch when the queue is long (sprint 7 got 0 tests in its hour this way)
    order = sorted(range(len(entries)), key=lambda i: (not sharing(entries[i], now), prio(entries[i]),
                                                       entries[i].get("id", 0)))
    shares = [e["share"] for e in entries if e.get("status") == "queued" and sharing(e, now)]
    share_room = int(room * max(shares) + 0.5) if shares else 0
    ok = [e for e in (entries[i] for i in order) if e.get("status") == "queued" and e.get("leverage", 1) <= max_lev
          and not held(e, now)]
    avail = {b: sum(1 for e in ok if bucket(e) == b) for b in mix}
    quota, left = {b: 0 for b in mix}, room
    while left > 0 and any(quota[b] < avail[b] for b in mix):
        open_b = [b for b in mix if quota[b] < avail[b] and mix[b] > 0]
        if not open_b:
            break
        tot = sum(mix[b] for b in open_b)
        give = {b: max(1, int(left * mix[b] / tot)) for b in open_b}
        for b in open_b:
            g = min(give[b], avail[b] - quota[b], left)
            quota[b] += g
            left -= g
            if left <= 0:
                break
    with LOG.open("a") as log:
        for e in (entries[i] for i in order):
            if room <= 0:
                break
            if e.get("status") != "queued" or e.get("leverage", 1) > max_lev or held(e, now):
                continue
            if sharing(e, now):
                if share_room <= 0:
                    continue
                share_room -= 1
            if quota.get(bucket(e), 0) <= 0:
                continue
            quota[bucket(e)] -= 1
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
                                  "family": e["family"], **({"timeframe": e["timeframe"]} if e.get("timeframe") else {})}) + "\n")
            added.append(e["name"])
            room -= 1
    save(entries)
    return added


def taken() -> tuple[set, set, int]:
    """Signatures, names and the highest id of every idea ever queued, archived ones included."""
    from . import archive
    from .evolve import signature
    es = load()
    sigs = {signature(e) for e in es} | archive.archived_signatures()
    names = {e["name"] for e in es} | archive.archived_names()
    top = max([e.get("id", 0) for e in es] + [archive.max_archived_id()])
    return sigs, names, top


def idea_key(strategy) -> str:
    """Which published rules a strategy is built from. Variants of the same idea (an equal-weight and an
    equal-risk blend of the same two rules, or the same rule on a sibling market) share a key, so they
    don't crowd each other out of the forward-test slots."""
    fam = getattr(strategy, "family", "")
    if not fam:
        return strategy.name
    if fam == "blend":
        return "+".join(sorted({p["family"] for p in (strategy.params or {}).get("parts", [])}))
    return fam


def passes(pipe: dict) -> dict:
    """Strategies that passed every pre-forward test, split by whether the luck check flags them."""
    ok, lucky = [], []
    for name, r in pipe.get("strategies", {}).items():
        passed = r.get("stage") in ("forward_test", "approved") or str(r.get("status", "")).startswith("passed")
        if passed:
            (lucky if r.get("luck_flag") else ok).append(name)
    return {"clean": ok, "luck_flagged": lucky}


def month_minutes_used() -> float | None:
    """Actions minutes this repo used so far this calendar month (UTC), from GitHub's run list; None if unknown.

    Each finished run counts its wall time rounded up to a minute; billing rounds per job, so this can read a bit
    low, which the reserve in research_queue covers."""
    import json
    import os
    import urllib.request
    from datetime import datetime, timezone
    repo, token = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not (repo and token):
        return None
    start = datetime.now(timezone.utc).strftime("%Y-%m-01")
    total = 0.0
    try:
        for page in range(1, 40):
            req = urllib.request.Request(
                f"https://api.github.com/repos/{repo}/actions/runs?per_page=100&page={page}&created=%3E%3D{start}",
                headers={"Authorization": f"Bearer {token}", "User-Agent": "auto-trader"})
            with urllib.request.urlopen(req, timeout=20) as r:
                runs = json.load(r).get("workflow_runs", [])
            if not runs:
                break
            for run in runs:
                a, b = run.get("run_started_at"), run.get("updated_at")
                if a and b:
                    secs = (datetime.fromisoformat(b.replace("Z", "+00:00"))
                            - datetime.fromisoformat(a.replace("Z", "+00:00"))).total_seconds()
                    total += max(1, -(-secs // 60))
    except Exception as exc:
        print(f"[continue] minutes lookup failed: {type(exc).__name__}")
        return None
    return total


def _days_left_in_month() -> int:
    import calendar
    t = date.today()
    return calendar.monthrange(t.year, t.month)[1] - t.day + 1


def should_continue(pipe: dict) -> tuple[bool, str]:
    """Whether the pipeline should immediately start another batch (see research_queue in settings)."""
    cfg = settings().get("research_queue", {})
    target = cfg.get("target_passes", 10)
    import os
    # public repos get unlimited free Actions minutes, so the minutes guard only applies to private ones
    public = os.environ.get("REPO_PRIVATE", "").lower() == "false"
    max_runs = cfg.get("max_chained_runs_per_day_public", 200) if public else cfg.get("max_chained_runs_per_day", 12)
    p = passes(pipe)
    counted = p["clean"] + (p["luck_flagged"] if cfg.get("count_luck_flagged", False) else [])
    if target and len(counted) >= target:
        return False, f"target reached: {len(counted)} passes ({len(p['luck_flagged'])} with a luck warning)"
    max_lev = cfg.get("max_etf_leverage", 1)
    queued = sum(1 for e in load() if e.get("status") == "queued" and e.get("leverage", 1) <= max_lev)
    if not queued:
        return False, "backlog empty: the daily research run will add ideas"
    today = date.today().isoformat()
    runs_today = sum(1 for r in pipe.get("runs", []) if str(r.get("at", "")).startswith(today))
    overhead = cfg.get("run_overhead_minutes", 4)
    free = cfg.get("monthly_free_minutes", 0)
    if not public and free:
        # Jaylen, 2026-12-09: never pause cloud testing while free minutes remain. Keep going until the month's free
        # pool is down to what trading, intraday and the dashboard need for the rest of the month.
        used = month_minutes_used()
        if used is not None:
            reserve = cfg.get("reserve_minutes_per_day", 25) * _days_left_in_month()
            last = next((r.get("minutes") for r in reversed(pipe.get("runs", [])) if r.get("minutes")), 20)
            room = free - reserve - used
            if room < last + overhead:
                return False, (f"free Actions minutes nearly used: {used:.0f} of {free} this month, {reserve} kept "
                               "for trading/dashboard until the month ends")
            return True, f"{queued} ideas queued, {len(counted)} passes so far, ~{room:.0f} free test minutes left this month"
    if runs_today >= max_runs:
        return False, f"daily cap of {max_runs} runs reached (protects free Actions minutes); resumes tomorrow"
    budget = 0 if public else cfg.get("daily_minutes", 0)
    used = sum((r.get("minutes") or 0) + overhead for r in pipe.get("runs", []) if str(r.get("at", "")).startswith(today))
    if budget and used >= budget:
        return False, f"daily Actions budget of {budget} min used (~{used:.0f} min today); resumes tomorrow"
    return True, f"{queued} ideas queued, {len(counted)} passes so far, run {runs_today + 1} today"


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
        mk = r.get("market") or {}
        e["result"] = {"sharpe": round(bt.get("sharpe", 0), 2), "max_drawdown": round(bt.get("max_drawdown", 0), 3),
                       "cagr": round(bt.get("cagr", 0), 4),
                       "excess_cagr": round(mk["excess_cagr"], 4) if mk.get("excess_cagr") is not None else None,
                       "trades": bt.get("trades"), "tests": r.get("tests"), "dsr": r.get("dsr"),
                       "tested_at": r.get("tested_at")}
    save(entries)
    counts: dict[str, int] = {}
    for e in entries:
        counts[e["status"]] = counts.get(e["status"], 0) + 1
    return counts
