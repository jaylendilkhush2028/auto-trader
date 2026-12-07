import json

import pytest

from autotrader import alerts, state


@pytest.fixture
def tmp_state(tmp_path, monkeypatch):
    monkeypatch.setattr(state, "STATE_DIR", tmp_path)
    return tmp_path


@pytest.fixture
def sent(monkeypatch):
    calls = []
    monkeypatch.setattr(alerts, "_post", lambda url, payload: calls.append((url, payload)))
    for k in ("DISCORD_WEBHOOK_URL", "TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID", "DASHBOARD_URL"):
        monkeypatch.delenv(k, raising=False)
    return calls


def test_no_channels_is_a_noop(sent):
    assert alerts.send("hi", ["x"]) == []
    assert sent == []


def test_discord_and_telegram(sent, monkeypatch):
    monkeypatch.setenv("DISCORD_WEBHOOK_URL", "https://discord.example/hook")
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "T")
    monkeypatch.setenv("TELEGRAM_CHAT_ID", "42")
    assert alerts.send("Title", ["line"]) == ["discord", "telegram"]
    (u1, p1), (u2, p2) = sent
    assert u1.endswith("/hook") and "**Title**" in p1["content"] and p1["allowed_mentions"] == {"parse": []}
    assert u2 == "https://api.telegram.org/botT/sendMessage" and p2["chat_id"] == "42" and "**" not in p2["text"]


def test_send_never_raises(monkeypatch):
    monkeypatch.setenv("DISCORD_WEBHOOK_URL", "https://discord.example/hook")
    monkeypatch.setattr(alerts, "_post", lambda *a: (_ for _ in ()).throw(OSError("down")))
    assert alerts.send("x") == []


def test_pipeline_pass_alert(sent, tmp_state, monkeypatch):
    monkeypatch.setenv("DISCORD_WEBHOOK_URL", "https://discord.example/hook")
    state.write("pipeline.json", {"strategies": {"s1": {"backtest": {"sharpe": 1.3, "cagr": 0.1, "max_drawdown": -0.08},
                                                        "forward": {"start": "2026-12-07", "end": "2026-12-28"}}}})
    alerts.after_pipeline({"promoted": ["s1"], "approved": [], "rundowns": []})
    assert len(sent) == 1 and "Strategy passed: s1" in sent[0][1]["content"] and "Sharpe 1.30" in sent[0][1]["content"]
    sent.clear()
    alerts.after_pipeline({"promoted": [], "approved": [], "rundowns": []})
    assert sent == []


def test_trade_loss_alert_fires_once(sent, tmp_state, monkeypatch):
    monkeypatch.setenv("DISCORD_WEBHOOK_URL", "https://discord.example/hook")
    state.write("account.json", {"account": {"equity": 98000, "last_equity": 100000, "simulated": False},
                                 "kill": {"killed": False}})
    state.write("equity_history.json", [{"date": "2026-12-04", "equity": 100000}])
    log = {"at": "2026-12-07T20:35:00Z", "orders": []}
    alerts.after_trade(log)
    assert any("down -2.00% today" in p["content"] for _, p in sent)
    n = len(sent)
    alerts.after_trade(log)  # second run the same day: no repeat
    assert len(sent) == n
    assert "loss:2026-12-07" in json.loads((tmp_state / "alerts.json").read_text())["sent"]


def test_drawdown_steps(sent, tmp_state, monkeypatch):
    monkeypatch.setenv("DISCORD_WEBHOOK_URL", "https://discord.example/hook")
    state.write("equity_history.json", [{"date": "2026-11-01", "equity": 100000}])
    state.write("account.json", {"account": {"equity": 94000, "last_equity": 94500, "simulated": False}})
    alerts.after_trade({"at": "2026-12-07T20:35:00Z"})
    assert sum("drawdown" in p["content"] for _, p in sent) == 1
    alerts.after_trade({"at": "2026-12-08T20:35:00Z"})
    assert sum("drawdown" in p["content"] for _, p in sent) == 1


def test_kill_switch_alert(sent, tmp_state, monkeypatch):
    monkeypatch.setenv("DISCORD_WEBHOOK_URL", "https://discord.example/hook")
    state.write("account.json", {"account": {"simulated": True}, "kill": {"killed": True, "reason": "daily loss limit hit"}})
    alerts.after_trade({"at": "2026-12-07T20:35:00Z"})
    assert len(sent) == 1 and "Trading halted" in sent[0][1]["content"]


def test_site_build(tmp_state):
    from pathlib import Path

    from autotrader import dashboard_data
    out = Path(dashboard_data.site())
    assert {"index.html", "app.js", "style.css", "dashboard.json"} <= {p.name for p in out.iterdir()}
    assert "strategies" in json.loads((out / "dashboard.json").read_text())
