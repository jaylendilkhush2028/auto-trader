"""Bundle everything the dashboard needs into state/dashboard.json."""
from __future__ import annotations

import json

from . import ledger, risk, state
from .config import ROOT, settings
from .strategy import discover


def build() -> dict:
    cfg = settings()
    pipe = state.read("pipeline.json", {"strategies": {}})
    led = ledger.load()
    strategies = []
    for stage, s in discover():
        rec = pipe["strategies"].get(s.name, {})
        res = state.read_result(s.name)
        sl = led["sleeves"].get(s.name)
        strategies.append({
            "name": s.name, "stage": stage, "status": rec.get("status", "waiting for first test"),
            "meta": s.meta(), "tests": rec.get("tests", {}), "reasons": rec.get("reasons", []),
            "backtest": res.get("stats") or rec.get("backtest", {}),
            "monte_carlo": res.get("monte_carlo", {}), "black_day": res.get("black_day", {}),
            "regime_perf": res.get("regime_perf", {}), "equity": res.get("equity", {}),
            "yearly": res.get("yearly", {}), "trades_recent": res.get("trades_recent", [])[-20:],
            "forward": rec.get("forward"), "live": ledger.stats(sl) if sl else None,
            "live_history": sl.get("history", [])[-120:] if sl else [],
            "history": rec.get("history", [])[-20:], "tested_at": rec.get("tested_at"),
        })
    research = []
    rl = ROOT / "research" / "log.jsonl"
    if rl.exists():
        for line in rl.read_text().splitlines()[-100:]:
            try:
                research.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    stage_by_name = {x["name"]: x for x in strategies}
    for r in research:
        st = stage_by_name.get(r.get("name"))
        if st:
            r["status"] = {"candidates": "waiting to be tested", "forward_test": "forward testing",
                           "approved": "approved", "rejected": "rejected"}[st["stage"]]
    reports = sorted(p.name for p in (ROOT / "reports").glob("*.md"))
    out = {
        "generated": state.now(),
        "config": {"capital": cfg["account"]["starting_capital"], "paper": cfg["trading"]["paper"],
                   "thresholds": {"backtest": cfg["backtest"]["pass"], "monte_carlo": cfg["monte_carlo"]["pass"],
                                  "black_day": {k: v for k, v in cfg["black_day"].items() if k != "events"},
                                  "forward": cfg["forward_test"]["pass"]},
                   "risk": cfg["risk"]},
        "account": state.read("account.json"), "equity_history": state.read("equity_history.json", []),
        "kill": risk.kill_status(), "strategies": strategies, "research": research[::-1],
        "reports": reports, "runs": pipe.get("runs", [])[-30:],
    }
    state.write("dashboard.json", out)
    return out
