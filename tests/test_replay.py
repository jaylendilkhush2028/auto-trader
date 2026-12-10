import gzip
import json

from autotrader import backlog, network_all, replay
from autotrader.regime import classify

DAILY = [e for e in backlog.load() if not e.get("timeframe") and e["family"] != "blend"]


def _gz(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")


def test_parse_names():
    assert replay.parse_names("[backtest] a_1, b-2  c\n`d`") == ["a_1", "b-2", "c", "d"]
    assert replay.parse_names("[backtest] ../etc/passwd x") == ["x"]


def test_recipes_and_laptop_blend(tmp_path):
    a, b = DAILY[0], DAILY[1]
    _gz(tmp_path / "archive" / "x.jsonl.gz", [{"name": "arch1", "entry": {**a, "name": "arch1"}, "record": {}, "result": None}])
    _gz(tmp_path / "laptop" / "batches" / "y.jsonl.gz", [
        {"name": "lap_1_x", "idea": {k: b[k] for k in ("family", "symbols", "params") if k in b}, "result": {"sharpe": 0.3}},
        {"name": "lap_2_blend", "idea": {"family": "blend", "parents": ["arch1", "lap_1_x"], "risk_parity": True},
         "result": {"sharpe": 0.4}},
        {"name": "lap_3_blend", "idea": {"family": "blend", "parents": ["nobody"], "risk_parity": False}, "result": {}}])
    book = replay.recipes(tmp_path, entries=[])
    assert replay.entry_for("arch1", book)["family"] == a["family"]
    e = replay.entry_for("lap_2_blend", book)
    assert e["params"]["risk_parity"] is True and len(e["params"]["parts"]) == 2
    assert set(a["symbols"]) | set(b["symbols"]) == set(e["symbols"])
    assert replay.entry_for("lap_3_blend", book) is None      # a parent it can't find: reported, not guessed


def test_replay_rebuilds_charts_and_merges(wide_market, tmp_path, monkeypatch):
    from autotrader.pipeline import test_strategy
    e = DAILY[2]
    full = {}
    test_strategy(backlog.make_strategy(e), wide_market, classify(wide_market.close["SPY"]), save=False, keep=full)
    c = replay.compact(full, points=100)
    assert 0 < len(c["equity"]["values"]) <= 101 and c["equity"]["dates"][-1] == full["equity"]["dates"][-1]
    assert c["monte_carlo"]["fan"] and c["black_day"] and len(c["trades_recent"]) <= 10
    json.dumps(c)   # stored as JSON

    detail = network_all._entry(e["name"], "rejected", "rejected (archived)", {"where": "archive"},
                                {"backtest": False}, None, {"sharpe": 0.5})
    replay.merge(detail, c)
    assert detail["equity"]["values"] and detail["tests"] == {"backtest": False}   # verdict untouched
    assert detail["backtest"]["sharpe"] == 0.5 and detail["meta"]["replayed"] == c["replayed_at"]

    # stored replays are found again (newest file wins)
    monkeypatch.setattr(replay, "REPLAY_DIR", tmp_path)
    _gz(tmp_path / "20261201T000000.jsonl.gz", [{**c, "replayed_at": "old"}])
    _gz(tmp_path / "20261202T000000.jsonl.gz", [c])
    assert replay.load_all()[e["name"]]["replayed_at"] == c["replayed_at"]


def test_run_writes_one_file(wide_market, tmp_path, monkeypatch):
    from autotrader import laptop
    e = DAILY[3]
    monkeypatch.setattr(replay, "REPLAY_DIR", tmp_path / "replays")
    monkeypatch.setattr(replay, "recipes", lambda: {e["name"]: e})
    monkeypatch.setattr(laptop, "_load_data", lambda entries: (wide_market, classify(wide_market.close["SPY"])))
    out = replay.run([e["name"], "not_a_known_idea"])
    assert out["done"] == [e["name"]] and out["missing"] == ["not_a_known_idea"]
    got = replay.load_all()
    assert got[e["name"]]["equity"]["values"]
