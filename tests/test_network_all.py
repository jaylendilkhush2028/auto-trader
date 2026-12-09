import gzip
import json

from autotrader import network_all


def _gz(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")


def test_collect_merges_live_archive_and_laptop(tmp_path):
    net = {"nodes": [{"id": "a", "kind": "mr", "family": "ibs_reversion", "sharpe": 1.2, "dd": -0.1, "passed": True,
                      "stage": "forward_test"},
                     {"id": "q", "kind": "mr", "family": "x", "sharpe": None, "stage": "queued"}]}
    _gz(tmp_path / "archive" / "1.jsonl.gz", [
        {"name": "a", "entry": {"family": "ibs_reversion"}, "record": {"backtest": {"sharpe": 0.1}}},   # live wins
        {"name": "b", "entry": {"family": "sma_trend"}, "record": {"backtest": {"sharpe": 0.7, "max_drawdown": -0.2},
                                                                     "tests": {"backtest": False}}, "result": None}])
    _gz(tmp_path / "laptop" / "batches" / "1.jsonl.gz", [
        {"name": "b", "idea": {"family": "x"}, "result": {"sharpe": 9}},                               # archive wins
        {"name": "c", "idea": {"family": "wf_model"}, "passed": False, "result": {"sharpe": 0.3, "max_drawdown": -0.4}},
        {"name": "d", "result": {"sharpe": 0.5}},                                                      # no idea: backlog
        {"name": "e", "result": {}}])                                                                  # no numbers: skip
    (tmp_path / "laptop" / "batches" / "2.jsonl.gz").write_bytes(b"broken")                           # never fatal
    rows = network_all.collect(net, [{"name": "d", "family": "intraday_orb"}], state_dir=tmp_path)
    assert set(rows) == {"a", "b", "c", "d"}
    assert rows["a"]["src"] == "live" and rows["a"]["st"] == 2 and rows["a"]["sharpe"] == 1.2
    assert rows["b"]["src"] == "archive" and rows["b"]["kind"] == "trend" and rows["b"]["st"] == 0
    assert rows["c"]["kind"] == "model" and rows["d"]["kind"] == "intraday"

    t = network_all.table(rows)
    assert t["total"] == 4 and t["by_source"] == {"live": 1, "archive": 1, "laptop": 2}
    assert t["cols"]["name"][0] == "a"                       # best Sharpe first
    assert t["cols"]["sharpe"][0] == 120 and t["cols"]["dd"][0] == -100
    assert all(len(v) == 4 for v in t["cols"].values())
    assert t["lookup"]["src"][t["cols"]["src"][-1]] in ("laptop", "archive")


def test_detail_files_cover_every_idea(tmp_path):
    _gz(tmp_path / "archive" / "1.jsonl.gz", [
        {"name": "b", "entry": {"family": "sma_trend", "symbols": ["SPY"], "summary": "trend"},
         "record": {"backtest": {"sharpe": 0.7, "max_drawdown": -0.2}, "tests": {"backtest": False}, "reasons": ["x"]},
         "result": {"stats": {"sharpe": 0.7, "max_drawdown": -0.2, "cagr": 0.05}, "yearly": {"2020": 0.1}}}])
    _gz(tmp_path / "laptop" / "batches" / "1.jsonl.gz", [
        {"name": "c", "idea": {"family": "wf_model", "symbols": ["DIA"], "params": {"refit": 5}}, "passed": False,
         "result": {"sharpe": 0.3, "max_drawdown": -0.4, "tests": {"backtest": False, "monte_carlo": True}}}])
    rows = network_all.collect({"nodes": [{"id": "a", "sharpe": 1, "dd": -0.1, "kind": "mr"}]}, [], state_dir=tmp_path,
                               recs={"a": {"backtest": {"sharpe": 1}}}, keep=True)
    out = tmp_path / "details"
    network_all.write_details(out, rows, skip={"a"})
    t = network_all.table(rows)
    shard = dict(zip(t["cols"]["name"], [t["lookup"]["shard"][i] if i >= 0 else None for i in t["cols"]["d"]]))
    assert shard["a"] is None and shard["b"] and shard["c"]
    b = json.loads((out / f"{shard['b']}.json").read_text())["b"]
    c = json.loads((out / f"{shard['c']}.json").read_text())["c"]
    assert b["yearly"] == {"2020": 0.1} and b["meta"]["where"] == "archive" and b["reasons"] == ["x"]
    assert c["meta"]["params"] == {"refit": 5} and c["reasons"] and c["status"] == "rejected on the MacBook"
    assert all("detail" not in x for x in rows.values())
