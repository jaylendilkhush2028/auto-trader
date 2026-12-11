import json
from datetime import datetime, timezone

from autotrader import trade_gate


def utc(*a):
    return datetime(*a, tzinfo=timezone.utc)


def test_window_covers_est_and_edt():
    # EST (UTC-5): 20:35 UTC = 15:35 ET; EDT (UTC-4): 19:35 UTC = 15:35 ET
    assert trade_gate.decide(utc(2026, 12, 9, 20, 35), "schedule", None)[0]
    assert trade_gate.decide(utc(2026, 7, 8, 19, 35), "schedule", None)[0]
    # the other UTC hour is outside the window in each season
    assert not trade_gate.decide(utc(2026, 12, 9, 19, 35), "schedule", None)[0]   # 14:35 ET
    assert not trade_gate.decide(utc(2026, 7, 8, 20, 35), "schedule", None)[0]    # 16:35 ET
    # too early for the trader (it trades only within 45 min of the close)
    assert not trade_gate.decide(utc(2026, 12, 9, 20, 5), "schedule", None)[0]


def test_late_cron_still_trades_once():
    assert trade_gate.decide(utc(2026, 12, 9, 20, 55), "schedule", None)[0]
    ok, why = trade_gate.decide(utc(2026, 12, 9, 20, 55), "schedule", "2026-12-09")
    assert not ok and "already traded" in why
    assert trade_gate.decide(utc(2026, 12, 9, 20, 55), "schedule", "2026-12-08")[0]


def test_weekend_and_manual():
    assert not trade_gate.decide(utc(2026, 12, 12, 20, 35), "schedule", None)[0]   # Saturday
    assert trade_gate.decide(utc(2026, 12, 12, 3, 0), "workflow_dispatch", "2026-12-12")[0]


def test_traded_day_reads_account(tmp_path):
    p = tmp_path / "account.json"
    assert trade_gate.traded_day(p) is None
    p.write_text(json.dumps({"last_run": {"traded_day": "2026-12-09"}}))
    assert trade_gate.traded_day(p) == "2026-12-09"
    p.write_text("{broken")
    assert trade_gate.traded_day(p) is None


def test_pipeline_never_writes_the_ledger():
    # trade.yml is the only writer of state/ledger.json (it runs in its own concurrency group)
    from pathlib import Path
    src = (Path(trade_gate.__file__).parent / "pipeline.py").read_text()
    assert "ledger.save(" not in src


def test_due_flag_uses_schedule_rules(tmp_path, monkeypatch):
    import subprocess, sys, json
    from pathlib import Path
    acct = tmp_path / "account.json"
    acct.write_text(json.dumps({"last_run": {}}))
    gate = Path(__file__).resolve().parents[1] / "autotrader" / "trade_gate.py"
    r = subprocess.run([sys.executable, str(gate), "--due"], env={"TRADE_GATE_ACCOUNT": str(acct), "PATH": ""},
                       capture_output=True, text=True)
    assert r.returncode in (0, 1) and "trade due:" in r.stderr and r.stdout == ""


def test_soon_only_in_the_hour_before_the_window():
    from zoneinfo import ZoneInfo
    tg = trade_gate
    ny = ZoneInfo("America/New_York")
    thu = datetime(2026, 12, 10, 14, 30, tzinfo=ny)
    assert tg.soon(thu, None)[0]
    assert not tg.soon(thu.replace(hour=13, minute=30), None)[0]     # too early
    assert not tg.soon(thu.replace(hour=15, minute=20), None)[0]     # already in the window (--due handles it)
    assert not tg.soon(thu, "2026-12-10")[0]                         # traded today
    assert not tg.soon(datetime(2026, 12, 12, 14, 30, tzinfo=ny), None)[0]   # Saturday
    assert tg.wait_seconds(thu) == 48 * 60                           # until 15:18 ET
    assert tg.wait_seconds(thu.replace(hour=15, minute=40)) == 0
    ok, _ = tg.decide(thu.replace(hour=15, minute=18), "schedule", None)
    assert ok
