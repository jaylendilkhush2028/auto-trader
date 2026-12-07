"""Bundle everything the dashboard needs into state/dashboard.json."""
from __future__ import annotations

import json

from . import ledger, risk, state
from .config import ROOT, settings
from .strategy import discover

KEEP_FULL_REJECTED = 30


def _source(s) -> dict:
    f = getattr(s, "file", None)
    try:
        return {"file": str(f.relative_to(ROOT)), "code": f.read_text()} if f else {}
    except (OSError, ValueError):
        return {}


def _rundown(rec: dict) -> str | None:
    rel = (rec.get("forward") or {}).get("rundown")
    p = ROOT / rel if rel else None
    return p.read_text() if p and p.exists() else None


def _network(pipe: dict) -> dict:
    """The strategy map written by the last pipeline run; rebuilt (without queueing anything) if missing."""
    net = state.read("network.json")
    if net.get("nodes"):
        return net
    try:
        from . import network
        return network.build(pipe)
    except Exception as exc:  # noqa: BLE001  the map must never break the dashboard
        print(f"[dashboard] network map skipped: {exc}")
        return {}


def build() -> dict:
    cfg = settings()
    pipe = state.read("pipeline.json", {"strategies": {}})
    led = ledger.load()
    iled = ledger.load(ledger.INTRADAY_FILE)
    strategies = []
    for stage, s in discover():
        rec = pipe["strategies"].get(s.name, {})
        res = state.read_result(s.name)
        sl = led["sleeves"].get(s.name) or iled["sleeves"].get(s.name)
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
            "rundown": _rundown(rec), **_source(s),
            "dsr": rec.get("dsr"), "luck_flag": rec.get("luck_flag", False),
            "forward_warning": rec.get("forward_warning", False),
        })
    # With hundreds of backlog tests, keep full charts only for live stages and the best rejects
    rej = sorted((x for x in strategies if x["stage"] == "rejected"),
                 key=lambda x: x["backtest"].get("sharpe", 0) or 0, reverse=True)
    keep_bt = ("sharpe", "cagr", "max_drawdown", "trades", "total_return", "years", "worst_day")
    for x in rej[KEEP_FULL_REJECTED:]:
        x.update(equity={}, trades_recent=[], live_history=[], regime_perf={}, history=[], yearly={},
                 monte_carlo={k: x["monte_carlo"].get(k) for k in ("profitable_pct", "within_dd_pct") if k in x["monte_carlo"]},
                 black_day={"passed": x["black_day"].get("passed")} if x["black_day"] else {},
                 backtest={k: x["backtest"].get(k) for k in keep_bt if k in x["backtest"]},
                 reasons=x["reasons"][:4],
                 meta={"description": x["meta"].get("description", "")[:300], "source": x["meta"].get("source", "")[:200]})
        x.pop("code", None)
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
            st.setdefault("research", []).append({k: r.get(k) for k in ("date", "summary", "source", "url")})
            r["status"] = {"candidates": "waiting to be tested", "forward_test": "forward testing",
                           "approved": "approved", "rejected": "rejected"}[st["stage"]]
    reports = sorted(p.name for p in (ROOT / "reports").glob("*.md"))
    out = {
        "generated": state.now(),
        "config": {"capital": cfg["account"]["starting_capital"], "paper": cfg["trading"]["paper"],
                   "thresholds": {"backtest": cfg["backtest"]["pass"], "monte_carlo": {**cfg["monte_carlo"]["pass"],
                                                  "block_size": cfg["monte_carlo"]["block_size"]},
                                  "black_day": {k: v for k, v in cfg["black_day"].items() if k != "events"},
                                  "forward": cfg["forward_test"]["pass"]},
                   "risk": cfg["risk"]},
        "account": state.read("account.json"), "equity_history": state.read("equity_history.json", []),
        "kill": risk.kill_status(), "strategies": strategies, "research": research[::-1],
        "reports": reports, "runs": pipe.get("runs", [])[-30:],
        "backlog": pipe.get("backlog", {}), "multiple_testing": pipe.get("multiple_testing", {}),
        "network": _network(pipe),
    }
    state.write("dashboard.json", out)
    return out


def snapshot() -> str:
    """One HTML file with CSS, JS and data inlined (for sharing without running a server)."""
    d = ROOT / "dashboard"
    html = (d / "index.html").read_text()
    data = json.dumps(build()).replace("</", "<\\/")
    html = html.replace('<link rel="stylesheet" href="style.css">', "<style>\n" + (d / "style.css").read_text() + "</style>")
    html = html.replace('<script src="app.js"></script>',
                        "<script>window.DASHBOARD_DATA = " + data + ";</script>\n<script>\n"
                        + (d / "app.js").read_text().replace("</script", "<\\/script") + "</script>")
    out = ROOT / "dist" / "dashboard.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html)
    return str(out)


def site() -> str:
    """dist/site/: index.html + app.js + style.css + dashboard.json, ready for a static host."""
    import shutil
    out = ROOT / "dist" / "site"
    out.mkdir(parents=True, exist_ok=True)
    for f in ("index.html", "app.js", "style.css"):
        shutil.copy(ROOT / "dashboard" / f, out / f)
    (out / "dashboard.json").write_text(json.dumps(build()))
    (out / "_headers").write_text("/*\n  X-Robots-Tag: noindex\n/dashboard.json\n  Cache-Control: no-store\n")
    return str(out)
