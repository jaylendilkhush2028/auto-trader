"""Cheap pre-check for the daily trading workflow (standard library only, runs before `pip install`).

GitHub's cron is best-effort: runs can start an hour late or not at all. So trade.yml fires several times in
the last hour before the New York close, and this gate decides whether a scheduled firing should do the real
work:
  - only on weekdays between `OPEN_MIN` and `CLOSE_MIN` minutes past 15:00 New York time (DST handled by
    zoneinfo, so the same UTC crons cover EST and EDT), and
  - only if no earlier run already traded today (state/account.json -> last_run.traded_day).
Manual runs (workflow_dispatch) always pass. Prints `run=true|false` for $GITHUB_OUTPUT plus a reason.

`--due` is the backup trigger (GitHub's cron on this repo stopped firing on 2026-12-09, so no trading run
happened that day): the pipeline and the watchdog run it after every run and dispatch trade.yml when it exits
0, i.e. when a scheduled firing would have gone through right now (weekday, 15:15-15:57 ET, not traded yet).

`--soon` (2026-12-11: no trading run on 12-09 or 12-10 because GitHub skipped every scheduled firing and no
pipeline run happened to end inside the 42-minute window) exits 0 during the hour before the window on a
weekday that hasn't traded yet. The pipeline then dispatches trade.yml with `wait: true`; that run sleeps until
the window opens (`--wait-seconds` prints how long), pulls the latest main, and passes the same check a
scheduled firing would, so several waiting runs still trade only once.

Run it by path (`python autotrader/trade_gate.py`), so it doesn't need the package's dependencies.
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
OPEN_MIN, CLOSE_MIN = 15, 57     # 15:15-15:57 ET: the trader itself trades only within 45 min of the close
ACCOUNT = Path(__file__).resolve().parents[1] / "state" / "account.json"


def traded_day(path: Path = ACCOUNT) -> str | None:
    try:
        return (json.loads(path.read_text()).get("last_run") or {}).get("traded_day")
    except (OSError, ValueError):
        return None


def decide(now_utc: datetime, event: str, last_traded: str | None) -> tuple[bool, str]:
    if event != "schedule":
        return True, f"{event}: manual runs always go"
    ny = now_utc.astimezone(NY)
    if ny.weekday() >= 5:
        return False, f"weekend in New York ({ny:%a %H:%M})"
    if last_traded == ny.date().isoformat():
        return False, f"already traded today ({last_traded})"
    if ny.hour != 15 or not (OPEN_MIN <= ny.minute <= CLOSE_MIN):
        return False, f"outside the trading window (New York time {ny:%H:%M})"
    return True, f"in the window (New York time {ny:%H:%M}), not traded yet today"


def soon(now_utc: datetime, last_traded: str | None, lead_min: int = 60) -> tuple[bool, str]:
    """True during the `lead_min` minutes before the window opens, on a weekday not traded yet."""
    ny = now_utc.astimezone(NY)
    if ny.weekday() >= 5:
        return False, f"weekend in New York ({ny:%a %H:%M})"
    if last_traded == ny.date().isoformat():
        return False, f"already traded today ({last_traded})"
    opens = ny.replace(hour=15, minute=OPEN_MIN, second=0, microsecond=0)
    left = (opens - ny).total_seconds() / 60
    if 0 < left <= lead_min:
        return True, f"window opens in {left:.0f} min (New York time {ny:%H:%M})"
    return False, f"not within {lead_min} min before the window (New York time {ny:%H:%M})"


def wait_seconds(now_utc: datetime, extra_min: int = 3) -> int:
    """Seconds until `extra_min` minutes after the window opens today (0 if already past)."""
    ny = now_utc.astimezone(NY)
    target = ny.replace(hour=15, minute=OPEN_MIN + extra_min, second=0, microsecond=0)
    return max(0, int((target - ny).total_seconds()))


def main() -> int:
    now = datetime.now(tz=ZoneInfo("UTC"))
    if "--wait-seconds" in sys.argv[1:]:
        print(min(wait_seconds(now), 75 * 60))
        return 0
    if "--soon" in sys.argv[1:]:
        acct = Path(os.environ.get("TRADE_GATE_ACCOUNT") or ACCOUNT)
        ok, why = soon(now, traded_day(acct))
        print(f"trade soon: {why}", file=sys.stderr)
        return 0 if ok else 1
    if "--due" in sys.argv[1:]:
        acct = Path(os.environ.get("TRADE_GATE_ACCOUNT") or ACCOUNT)   # the pipeline passes main's latest copy
        ok, why = decide(datetime.now(tz=ZoneInfo("UTC")), "schedule", traded_day(acct))
        print(f"trade due: {why}", file=sys.stderr)
        return 0 if ok else 1
    ok, why = decide(now, os.environ.get("TRADE_GATE_EVENT") or os.environ.get("GITHUB_EVENT_NAME", "workflow_dispatch"),
                     traded_day())
    print(f"trade gate: {why}", file=sys.stderr)
    print(f"run={'true' if ok else 'false'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
