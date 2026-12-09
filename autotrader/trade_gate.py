"""Cheap pre-check for the daily trading workflow (standard library only, runs before `pip install`).

GitHub's cron is best-effort: runs can start an hour late or not at all. So trade.yml fires several times in
the last hour before the New York close, and this gate decides whether a scheduled firing should do the real
work:
  - only on weekdays between `OPEN_MIN` and `CLOSE_MIN` minutes past 15:00 New York time (DST handled by
    zoneinfo, so the same UTC crons cover EST and EDT), and
  - only if no earlier run already traded today (state/account.json -> last_run.traded_day).
Manual runs (workflow_dispatch) always pass. Prints `run=true|false` for $GITHUB_OUTPUT plus a reason.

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


def main() -> int:
    ok, why = decide(datetime.now(tz=ZoneInfo("UTC")), os.environ.get("GITHUB_EVENT_NAME", "workflow_dispatch"),
                     traded_day())
    print(f"trade gate: {why}", file=sys.stderr)
    print(f"run={'true' if ok else 'false'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
