"""Command line: python -m autotrader <command>"""
from __future__ import annotations

import argparse
import json


def main(argv=None):
    p = argparse.ArgumentParser(prog="autotrader")
    sub = p.add_subparsers(dest="cmd", required=True)
    sp = sub.add_parser("pipeline", help="test candidates, promote/reject, finish forward tests")
    sp.add_argument("--retest-all", action="store_true", help="also refresh numbers for later stages")
    tp = sub.add_parser("trade", help="daily trading run (paper)")
    tp.add_argument("--dry-run", action="store_true")
    tp.add_argument("--force", action="store_true", help="trade even if not near the close")
    ip = sub.add_parser("intraday", help="intraday forward tests: one pass now (or --loop through the session)")
    ip.add_argument("--loop", action="store_true", help="stay up and run once per bar until the close")
    ip.add_argument("--forever", action="store_true", help="run every market day (for your own computer)")
    ip.add_argument("--sync", action="store_true", help="pull from / push accounts to GitHub around each pass")
    lp = sub.add_parser("laptop", help="test daily ideas nonstop on this computer, saving to GitHub every hour")
    lp.add_argument("--backup-now", action="store_true", help="only push waiting results to GitHub, then exit")
    lp.add_argument("--batches", type=int, default=None, help="stop after this many batches")
    lp.add_argument("--no-sync", action="store_true", help="don't touch GitHub (for trying it out)")
    sub.add_parser("intraday-seed", help="write the intraday rule seeds that don't exist yet into candidates/")
    bp = sub.add_parser("backtest", help="test one strategy file without moving it")
    bp.add_argument("path")
    qp = sub.add_parser("queue", help="move the next backlog ideas into strategies/candidates/")
    qp.add_argument("--n", type=int, default=None, help="how many backlog ideas should be waiting")
    sub.add_parser("backlog", help="summarise research/backlog.jsonl")
    sub.add_parser("continue", help="exit 0 if another batch should start right away, 1 if not")
    sub.add_parser("dashboard", help="rebuild state/dashboard.json")
    nw = sub.add_parser("network", help="rebuild the strategy network map (state/network.json)")
    nw.add_argument("--propose", action="store_true", help="also queue new low-correlation blends into the backlog")
    sub.add_parser("snapshot", help="write a single self-contained dashboard file to dist/dashboard.html")
    sub.add_parser("site", help="build the hostable dashboard folder dist/site/ (for Cloudflare Pages / Netlify)")
    sub.add_parser("refresh", help="refresh the account snapshot + dashboard data without trading")
    np_ = sub.add_parser("notify", help="send a Discord/Telegram alert (no-op without the secrets)")
    np_.add_argument("--test", action="store_true", help="send a test message")
    np_.add_argument("--failed", metavar="WORKFLOW", help="report that a GitHub Actions run failed")
    np_.add_argument("--url", default="", help="link to the failed run")
    sv = sub.add_parser("serve", help="serve the dashboard locally")
    sv.add_argument("--port", type=int, default=8000)
    kp = sub.add_parser("kill", help="halt trading (and flatten on next run)")
    kp.add_argument("reason", nargs="?", default="manual")
    sub.add_parser("unkill", help="re-enable trading")
    sub.add_parser("status", help="print kill switch + account snapshot")
    mp = sub.add_parser("ml-generate", help="design + screen neural-net strategies into candidates/")
    mp.add_argument("--budget-minutes", type=float, default=10)
    mp.add_argument("--max-designs", type=int, default=120)
    mp.add_argument("--max-new", type=int, default=2)
    mp.add_argument("--seed", type=int, default=None)
    cp = sub.add_parser("custom-add", help="queue a strategy built in the dashboard (JSON spec) into candidates/")
    cp.add_argument("--file", help="file holding the JSON spec (or text with a ```json block)")
    cp.add_argument("--env", help="name of an environment variable holding that text (used by the GitHub Action)")
    cp.add_argument("--check", action="store_true", help="only check the spec, don't write anything")
    ob = sub.add_parser("obsidian", help="write every test result as an Obsidian vault (linked notes + graph)")
    ob.add_argument("--vault", default=None, help="vault folder (default dist/obsidian/Auto Trader Brain)")
    ob.add_argument("--zip", default=None, help="also zip the vault to this file")
    rp = sub.add_parser("replay", help="re-run full backtests of ideas whose charts weren't kept (display only)")
    rp.add_argument("--names", default="", help="names, comma or space separated (or an issue title '[backtest] a, b')")
    rp.add_argument("--env", help="name of an environment variable holding the names (issue title + body)")
    rp.add_argument("--auto", type=int, default=0, help="also re-run up to this many of the best ideas without charts")
    rp.add_argument("--minutes", type=float, default=None, help="time budget (requested names always run)")
    sr = sub.add_parser("sprint", help="2-hour research sprints: report the last one, queue the next")
    sr.add_argument("action", choices=["run", "plan", "report", "pick", "status"])
    sr.add_argument("--new-category", default=None, help="the invented category (sprint_families.NEW_CATEGORIES)")
    sr.add_argument("--id", type=int, default=None, help="sprint to report on (default: the latest)")
    sr.add_argument("--seed", type=int, default=None)
    sr.add_argument("--dry-run", action="store_true", help="plan without saving anything")
    mu = sub.add_parser("merge-upstream", help="after the results commit is rebased: add back other writers' new ideas")
    mu.add_argument("--base", required=True)
    mu.add_argument("--upstream", required=True)
    a = p.parse_args(argv)

    if a.cmd == "pipeline":
        from . import alerts, dashboard_data, pipeline
        summary = pipeline.run(retest_all=a.retest_all)
        print(json.dumps(summary, indent=1))
        alerts.safe(alerts.after_pipeline, summary)
        dashboard_data.build()
    elif a.cmd == "merge-upstream":
        from . import merge_upstream
        print(json.dumps(merge_upstream.merge(a.base, a.upstream)))
    elif a.cmd == "laptop":
        from . import laptop
        if a.backup_now:
            raise SystemExit(0 if laptop.Store().backup() else 1)
        laptop.run(max_batches=a.batches, sync=not a.no_sync)
    elif a.cmd == "sprint":
        from . import backlog, sprint
        if a.action == "run":
            out = sprint.run(a.new_category, seed=a.seed)
            if out["previous_report"]:
                print(out["previous_report"])
            print(sprint.fmt_plan(out["sprint"]))
        elif a.action == "plan":
            rec = sprint.plan(a.new_category, seed=a.seed, save=not a.dry_run)
            rec.pop("ideas", None)
            print(sprint.fmt_plan(rec))
        elif a.action == "report":
            print(sprint.report(a.id))
        elif a.action == "pick":
            print(json.dumps(sprint.pick(backlog.load(), sprint.laptop_records()), indent=1))
        else:
            lap = sprint.laptop_records()
            print(json.dumps({"throughput": sprint.throughput(lap),
                              "categories": sprint.category_stats(backlog.load(), lap),
                              "last_sprint": (sprint.load_log() or [None])[-1]}, indent=1))
    elif a.cmd == "intraday-seed":
        from . import intraday_rules
        print(json.dumps(intraday_rules.seed(), indent=1))
    elif a.cmd == "intraday":
        from . import intraday_live
        if a.forever:
            intraday_live.forever(sync=a.sync)
        elif a.loop:
            intraday_live.loop(sync=a.sync)
        else:
            print(json.dumps(intraday_live.run_once(), indent=1, default=str))
    elif a.cmd == "trade":
        from . import alerts, dashboard_data, trader
        log = trader.run(dry_run=a.dry_run, force=a.force)
        print(json.dumps(log, indent=1, default=str))
        if not a.dry_run:
            alerts.safe(alerts.after_trade, log)
        dashboard_data.build()
    elif a.cmd == "backtest":
        from pathlib import Path

        from .pipeline import load_market
        from .regime import classify
        from .config import settings
        from .pipeline import test_strategy
        from .strategy import load_file
        s = load_file(Path(a.path))
        data = load_market()
        out = test_strategy(s, data, classify(data.close[settings()["universe"]["benchmark"]]))
        print(json.dumps(out, indent=1, default=str))
    elif a.cmd == "queue":
        from . import backlog
        print(json.dumps(backlog.fill(a.n), indent=1))
    elif a.cmd == "backlog":
        from . import backlog, state
        print(json.dumps(backlog.sync(state.read("pipeline.json", {"strategies": {}})), indent=1))
    elif a.cmd == "continue":
        import sys

        from . import backlog, state
        go, why = backlog.should_continue(state.read("pipeline.json", {"strategies": {}}))
        print(("continue: " if go else "stop: ") + why)
        sys.exit(0 if go else 1)
    elif a.cmd == "dashboard":
        from . import dashboard_data
        dashboard_data.build()
    elif a.cmd == "network":
        from . import network, state
        if a.propose:
            out = network.run()
        else:
            out = network.build()
            state.write(network.FILE, out)
        print(json.dumps({"nodes": len(out["nodes"]), "edges": len(out["edges"]), "queued": out["queued_now"]}, indent=1))
    elif a.cmd == "snapshot":
        from . import dashboard_data
        print(dashboard_data.snapshot())
    elif a.cmd == "site":
        from . import dashboard_data
        print(dashboard_data.site())
    elif a.cmd == "refresh":
        from . import dashboard_data, trader
        print(json.dumps(trader.refresh(), indent=1, default=str))
        dashboard_data.build()
    elif a.cmd == "notify":
        from . import alerts  # standard library only, so this works even if pip install failed
        if a.failed:
            sent = alerts.send(f"❌ {a.failed} run failed", ["Open the run to see which step broke.", a.url])
        elif a.test:
            sent = alerts.send("🔔 Auto Trader test alert", ["Alerts are working. You'll hear from me when a "
                               "strategy passes, the paper account loses money, or a run fails."])
        else:
            p.error("notify needs --test or --failed")
        print("sent to: " + (", ".join(sent) if sent else "nothing (no DISCORD_WEBHOOK_URL / TELEGRAM_* / SMTP_* secrets set, or the send failed)"))
    elif a.cmd == "serve":
        import functools
        import http.server

        from . import dashboard_data
        from .config import ROOT
        dashboard_data.build()

        class Handler(http.server.SimpleHTTPRequestHandler):
            def do_GET(self):  # details/<name>.json come from memory, not from files in state/
                path = self.path.split("?")[0]
                if path.startswith("/state/details/") and path.endswith(".json"):
                    from urllib.parse import unquote
                    d = dashboard_data.detail(unquote(path[len("/state/details/"):-5]))
                    body = json.dumps(d, default=str).encode() if d else b"{}"
                    self.send_response(200 if d else 404)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                    return
                if path == "/state/network_all.json":   # every tested idea, built on first request
                    if not hasattr(Handler, "_all"):
                        from . import network_all
                        data = dashboard_data.build()
                        Handler._all = json.dumps(network_all.build(dashboard_data._network_nodes(data), data.get("generated", ""))).encode()
                    body = Handler._all
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                    return
                if path.startswith("/api/"):   # the AI chat needs the hosted Worker; the page falls back to built-in answers
                    return self._json(200 if path == "/api/health" else 404, {"ai": False} if path == "/api/health" else {"error": "not found"})
                super().do_GET()

            def do_POST(self):
                self._json(503, {"error": "ai_unavailable"})

            def _json(self, code, obj):
                body = json.dumps(obj).encode()
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        h = functools.partial(Handler, directory=str(ROOT))
        print(f"Dashboard: http://localhost:{a.port}/dashboard/")
        http.server.ThreadingHTTPServer(("127.0.0.1", a.port), h).serve_forever()
    elif a.cmd == "kill":
        from . import risk
        risk.KILL_FILE.write_text(a.reason + "\n")
        risk.trip(a.reason)
        print("Kill switch ON. Commit + push KILL_SWITCH so the scheduled job sees it.")
    elif a.cmd == "unkill":
        from . import risk
        risk.reset()
        print("Kill switch OFF.")
    elif a.cmd == "ml-generate":
        from .ml import generator
        print(json.dumps(generator.run(budget_minutes=a.budget_minutes, max_designs=a.max_designs,
                                       max_new=a.max_new, seed=a.seed), indent=1))
    elif a.cmd == "replay":
        import os
        from . import replay
        text = a.names + "\n" + (os.environ.get(a.env, "") if a.env else "")
        out = replay.run(replay.parse_names(text), auto=a.auto, minutes=a.minutes)
        print(json.dumps(out, indent=1))
    elif a.cmd == "custom-add":
        import os
        import sys
        from pathlib import Path

        from . import custom
        text = Path(a.file).read_text() if a.file else os.environ.get(a.env or "", "") if a.env else sys.stdin.read()
        try:
            spec = custom.spec_from_text(text)
            out = {"ok": True, "spec": custom.check(spec)} if a.check else {"ok": True, **custom.add(spec)}
        except custom.SpecError as exc:
            out = {"ok": False, "error": str(exc)}
        print(json.dumps(out, indent=1))
        sys.exit(0 if out["ok"] else 2)
    elif a.cmd == "obsidian":
        from . import obsidian
        print(json.dumps(obsidian.build(vault=a.vault, zip_path=a.zip), indent=1))
    elif a.cmd == "status":
        from . import risk, state
        print(json.dumps({"kill": risk.kill_status(), "account": state.read("account.json").get("account")}, indent=1))


if __name__ == "__main__":
    main()
