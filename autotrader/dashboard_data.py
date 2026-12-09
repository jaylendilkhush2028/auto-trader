"""Bundle everything the dashboard needs into state/dashboard.json."""
from __future__ import annotations

import json

from . import ledger, risk, state
from .config import ROOT, settings
from .strategy import discover

KEEP_FULL_REJECTED = 30
DETAILS_DIR = "details"  # per-strategy detail files, next to dashboard.json, loaded when a strategy is opened
_FULL: dict[str, dict] = {}  # full entries of the strategies trimmed from the last build (for `serve` / `site`)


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


def _market(mk: dict | None) -> dict | None:
    """Strategy vs SPY buy-and-hold over the strategy's own backtest dates (beat-the-market rule)."""
    if not mk or not mk.get("available"):
        return None
    return {k: (round(mk[k], 4) if isinstance(mk.get(k), float) else mk.get(k))
            for k in ("benchmark", "total_return", "bench_total_return", "excess_total_return", "cagr", "bench_cagr",
                      "excess_cagr", "beats", "start", "end")}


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


def _repo() -> str | None:
    """owner/name of the GitHub repo (the strategy builder opens issues there)."""
    import os
    import re
    import subprocess
    if os.environ.get("GITHUB_REPOSITORY"):
        return os.environ["GITHUB_REPOSITORY"]
    try:
        url = subprocess.run(["git", "config", "--get", "remote.origin.url"], cwd=ROOT, capture_output=True,
                             text=True, timeout=5).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None
    m = re.search(r"github\.com[:/]+([\w.-]+/[\w.-]+?)(?:\.git)?/?$", url) or re.search(r"/git/([\w.-]+/[\w.-]+?)(?:\.git)?/?$", url)
    return m.group(1) if m else None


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
            "market": _market(rec.get("market") or res.get("market")),
        })
    # With hundreds of backlog tests, dashboard.json keeps full charts only for live stages and the best
    # rejects; every other strategy keeps summary numbers there, and its full results (curves, Monte Carlo,
    # black-day, trades, code) go to details/<name>.json, which the dashboard loads when it's opened.
    rej = sorted((x for x in strategies if x["stage"] == "rejected"),
                 key=lambda x: x["backtest"].get("sharpe", 0) or 0, reverse=True)
    keep_bt = ("sharpe", "cagr", "max_drawdown", "trades", "total_return", "years", "worst_day")
    _FULL.clear()
    for x in rej[KEEP_FULL_REJECTED:]:
        _FULL[x["name"]] = dict(x)
        x["details"] = True
        x.update(equity={}, trades_recent=[], live_history=[], regime_perf={}, history=[], yearly={},
                 monte_carlo={k: x["monte_carlo"].get(k) for k in ("profitable_pct", "within_dd_pct") if k in x["monte_carlo"]},
                 black_day={"passed": x["black_day"].get("passed")} if x["black_day"] else {},
                 backtest={k: x["backtest"].get(k) for k in keep_bt if k in x["backtest"]},
                 reasons=x["reasons"][:3],
                 meta={"description": x["meta"].get("description", "")[:200], "source": x["meta"].get("source", "")[:120]})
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
            if st.get("details"):
                _FULL[st["name"]]["research"] = st["research"]
            r["status"] = {"candidates": "waiting to be tested", "forward_test": "forward testing",
                           "approved": "approved", "rejected": "rejected"}[st["stage"]]
    reports = sorted(p.name for p in (ROOT / "reports").glob("*.md"))
    out = {
        "generated": state.now(),
        "config": {"capital": cfg["account"]["starting_capital"], "paper": cfg["trading"]["paper"], "repo": _repo(),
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
        # rejected ideas moved to state/archive (see autotrader/archive.py): counted, not listed
        "archive": {k: (pipe.get("archive") or {}).get(k) for k in ("count", "by_bucket", "files", "last_file")},
        "storage": {k: (pipe.get("storage") or {}).get(k) for k in ("mode", "level", "pct", "worst", "limits", "checked")},
    }
    state.write("dashboard.json", out)
    return out


def detail(name: str) -> dict | None:
    """Full results of one strategy that dashboard.json only summarises (None if it isn't trimmed)."""
    if not _FULL:
        build()
    return _FULL.get(name)


def detail_filename(name: str) -> str:
    return "".join(c for c in name if c.isalnum() or c in "_-") + ".json"


def write_details(folder) -> int:
    """Write details/<name>.json for every trimmed strategy into folder; returns how many."""
    import shutil
    from pathlib import Path
    d = Path(folder) / DETAILS_DIR
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    for name, x in _FULL.items():
        (d / detail_filename(name)).write_text(json.dumps(x, separators=(",", ":"), default=str))
    return len(_FULL)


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
    """dist/site/: index.html + app.js + style.css + dashboard.json + details/, ready for a static host."""
    import shutil
    out = ROOT / "dist" / "site"
    out.mkdir(parents=True, exist_ok=True)
    for f in ("index.html", "app.js", "style.css"):
        shutil.copy(ROOT / "dashboard" / f, out / f)
    (out / "dashboard.json").write_text(json.dumps(build()))
    write_details(out)
    (out / "_headers").write_text("/*\n  X-Robots-Tag: noindex\n/dashboard.json\n  Cache-Control: no-store\n/details/*\n  Cache-Control: no-cache\n")
    return str(out)
