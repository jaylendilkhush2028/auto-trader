"""Forward tests that were running before the bot was switched off start over (forward_test.restart_on)."""
from autotrader import ledger, pipeline, trader
from autotrader.config import settings


def _cut(monkeypatch, day="2026-12-31"):
    monkeypatch.setitem(settings()["forward_test"], "restart_on", day)


def test_old_forward_test_gets_a_fresh_clock_once(monkeypatch):
    _cut(monkeypatch)
    rec = {"forward": {"start": "2026-12-09", "review": "2026-12-30", "end": "2027-02-07",
                       "checkpoints": {"day3": {"passed": False}}}, "forward_warning": True, "history": []}
    assert pipeline._restart_after_pause(rec) == {"start": "2026-12-31"}
    assert "forward_warning" not in rec
    rec["forward"]["checkpoints"] = {"day3": {"passed": True}}
    assert pipeline._restart_after_pause(rec)["checkpoints"]  # second run leaves it alone
    assert len(rec["history"]) == 1


def test_later_or_no_restart_leaves_tests_alone(monkeypatch):
    _cut(monkeypatch)
    rec = {"forward": {"start": "2027-01-04", "review": "2027-01-25"}}
    assert pipeline._restart_after_pause(rec)["review"] == "2027-01-25"
    _cut(monkeypatch, None)
    assert not ledger.before_restart("2020-01-01")


def test_trader_reopens_old_accounts_once(monkeypatch, tmp_path, market):
    _cut(monkeypatch)
    monkeypatch.setattr("autotrader.state.STATE_DIR", tmp_path)
    monkeypatch.setattr(trader, "has_alpaca_keys", lambda: False)
    monkeypatch.setattr(trader.state, "now", lambda: "2026-12-31T20:20:00Z")

    class S:
        name, symbols = "s", ["SPY"]

        def target(self, data):
            return data.close[["SPY"]] * 0 + 0.5

    monkeypatch.setattr(trader, "is_intraday", lambda s: False)
    monkeypatch.setattr(trader, "discover", lambda st: [(st, S())] if st == "forward_test" else [])
    monkeypatch.setattr(trader, "latest_bars_alpaca", lambda syms: {
        s: _bars(market, s) for s in market.close.columns})
    ledger.save({"sleeves": {"s": {"purpose": "forward_test", "start_capital": 100000, "cash": 5.0,
                                   "positions": {"SPY": 1.0}, "opened": "2026-12-11",
                                   "history": [{"date": "2026-12-11", "equity": 99985.0}]}}})
    trader.run(force=True)
    sl = ledger.load()["sleeves"]["s"]
    assert sl["opened"] == "2026-12-31" and len(sl["history"]) == 1
    assert abs(sl["history"][0]["equity"] - 100000) < 200
    log = trader.run(force=True)
    assert not any("restarted" in n for n in log["notes"])


def _bars(market, sym):
    import pandas as pd
    return pd.DataFrame({f: getattr(market, f)[sym] for f in ("open", "high", "low", "close", "volume")})
