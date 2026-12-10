"""Every test result as an Obsidian vault: a "second brain" of linked notes with a graph view.

Jaylen asked (2026-12-10) to browse the results in Obsidian instead of the dashboard map. A vault is only a folder of
markdown files, so this writes one (dist/obsidian/Auto Trader Brain/) and optionally zips it. Nothing here feeds
back into testing; it is display only and rebuilt from scratch every time.

Notes and links (the graph):
  Home -> categories (sprint.categories) -> rules (families) -> strategies.
  Strategy notes exist for every pass, forward test, approved strategy and waiting candidate, the best ideas of
  every rule, the closest near-misses, and their parents / blend partners. Links: rule, category, sprint,
  bred-from, blended-with, blend parts, and "moves like" (monthly-return correlation >= 0.8, state/network.json).
  Every sprint report is a note linked to the categories it worked on.
The long tail (~200k ideas) would freeze the graph, so every tested idea is listed, unlinked, in table pages under
"All tested/" (one set of pages per rule), and summarised on its rule's note.
"""
from __future__ import annotations

import json
import re
import shutil
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

from .config import ROOT, STATE_DIR

VAULT_NAME = "Auto Trader Brain"
OUT = ROOT / "dist" / "obsidian"
PAGE_ROWS = 2000           # rows per "All tested" page (bigger tables get slow to scroll in Obsidian)
TOP_PER_RULE = 10          # best ideas of each rule that get their own note
NEAR_MISSES = 1000         # closest failed ideas (by sprint.score) that get their own note
LINEAGE_DEPTH = 3          # parents / partners of noted strategies pulled in, this many steps back
GENERATED = ["Home.md", "Strategies", "Rules", "Categories", "Sprints", "All tested"]
REPO_URL = "https://github.com/jaylendilkhush2028/auto-trader"

STAGE_LABEL = {"approved": "Approved", "forward_test": "Forward testing", "candidates": "Waiting to be tested",
               "passed": "Passed every test", "rejected": "Rejected"}
TEST_LABEL = {"backtest": "Backtest", "market": "Beat SPY", "monte_carlo": "Monte Carlo", "black_day": "Crash days"}


# ------------------------------------------------------------------ small helpers
def _f(v, nd=2):
    try:
        return f"{float(v):.{nd}f}"
    except (TypeError, ValueError):
        return "-"


def _pct(v, nd=1, sign=False):
    try:
        x = float(v) * 100
    except (TypeError, ValueError):
        return "-"
    return f"{x:+.{nd}f}%" if sign else f"{x:.{nd}f}%"


def _cell(s) -> str:
    return str(s).replace("|", "/").replace("\n", " ").strip()


def rule_note(family: str) -> str:
    return f"{family or 'unknown'} (rule)"


def cat_note(cat: str) -> str:
    return f"{cat} (category)"


def sprint_note(i) -> str:
    return f"Sprint {int(i)}"


def link(target: str, label: str | None = None) -> str:
    safe = _safe(target)
    label = label or target
    return f"[[{safe}|{label}]]" if label != safe else f"[[{safe}]]"


def tlink(target: str, label: str | None = None) -> str:
    """A link inside a markdown table: the alias bar must be escaped or it splits the cell."""
    return link(target, label).replace("|", "\\|")


def _safe(name: str) -> str:
    return re.sub(r'[\\/:*?"<>|#^\[\]]', "_", name)


def _sprint_of(name: str, entry: dict | None) -> int | None:
    if entry and entry.get("sprint") is not None:
        try:
            return int(entry["sprint"])
        except (TypeError, ValueError):
            pass
    m = re.match(r"sp(\d+)_", name)
    return int(m.group(1)) if m else None


def _category(family: str, tf: str | None, lookup: dict) -> str:
    from .sprint import category_of
    if family == "blend":
        return "blend"
    if tf and tf != "1d":
        rule = family[len("intraday_"):] if family.startswith("intraday_") else family
        return lookup.get("rule:" + rule) or lookup.get("rule:pa_" + rule) or lookup.get(family, "other")
    return category_of({"family": family}, lookup)


def _status(x: dict) -> str:
    stage = (x.get("detail") or {}).get("stage")
    if stage in ("approved", "forward_test", "candidates"):
        return stage
    return "passed" if x.get("st") else "rejected"


def _excess(x: dict):
    return ((x.get("detail") or {}).get("market") or {}).get("excess_cagr")


def _score(x: dict) -> float:
    from .sprint import score
    return score({"sharpe": x.get("sharpe"), "max_drawdown": x.get("dd"), "excess_cagr": _excess(x)})


def _parts(meta: dict) -> list[str]:
    parts = (meta.get("params") or {}).get("parts") if isinstance(meta.get("params"), dict) else None
    return [p.get("family") for p in parts or [] if isinstance(p, dict) and p.get("family")]


def _rule_doc(fam: str) -> str:
    try:
        from .families import FAMILIES
        fn = FAMILIES.get(fam)
    except Exception:  # noqa: BLE001
        fn = None
    doc = ((fn.__doc__ if fn is not None else "") or "").strip()
    return re.sub(r"\s*\n\s*", " ", doc)


# ------------------------------------------------------------------ data
def load(state_dir: Path = STATE_DIR) -> dict:
    """Everything the vault needs, from the same sources as the dashboard's "Everything tested" map."""
    from . import backlog, network_all, sprint, state
    try:
        net = json.loads((state_dir / "network.json").read_text())
    except (OSError, ValueError):
        net = {}
    entries = backlog.load()
    pipe = state.read("pipeline.json", {"strategies": {}})
    recs = pipe.get("strategies", {})
    rows = network_all.collect(net, entries, state_dir=state_dir, recs=recs, keep=True)
    try:
        sprints = sprint.load_log()
    except Exception:  # noqa: BLE001
        sprints = []
    try:
        cats = sprint.categories()
    except Exception:  # noqa: BLE001
        cats = {}
    try:
        from .sprint_families import NEW_CATEGORIES
    except Exception:  # noqa: BLE001
        NEW_CATEGORIES = {}
    return {"rows": rows, "entries": {e["name"]: e for e in entries if e.get("name")}, "recs": recs, "net": net,
            "pipeline": pipe, "sprints": sprints, "categories": cats, "new_categories": NEW_CATEGORIES}


def choose(rows: dict[str, dict], recs: dict, top: int = TOP_PER_RULE, near: int = NEAR_MISSES,
           depth: int = LINEAGE_DEPTH) -> dict[str, str]:
    """name -> why it gets its own note."""
    why: dict[str, str] = {}
    for n, x in rows.items():
        st = _status(x)
        if st != "rejected":
            why[n] = st
    for n, r in recs.items():                                # live stages the network didn't list
        if n in rows and r.get("stage") in ("approved", "forward_test", "candidates"):
            why.setdefault(n, r["stage"])
    by_rule: dict[str, list] = defaultdict(list)
    for n, x in rows.items():
        by_rule[x.get("family") or ""].append(n)
    for fam, names in by_rule.items():
        names.sort(key=lambda n: (-(rows[n].get("sharpe") or -99), n))
        for n in names[:top]:
            why.setdefault(n, "best of its rule")
    misses = sorted((n for n, x in rows.items() if not x.get("st") and n not in why),
                    key=lambda n: (-_score(rows[n]), -(rows[n].get("sharpe") or -99), n))
    for n in misses[:near]:
        why[n] = "near miss"
    frontier = list(why)
    for _ in range(depth):
        nxt = []
        for n in frontier:
            for k in ("parent", "partner"):
                p = rows[n].get(k) if n in rows else None
                if p and p in rows and p not in why:
                    why[p] = "ancestor"
                    nxt.append(p)
        frontier = nxt
    return why


# ------------------------------------------------------------------ notes
def _frontmatter(d: dict) -> str:
    lines = ["---"]
    for k, v in d.items():
        if v is None or v == "" or v == []:
            continue
        if isinstance(v, list):
            lines.append(f"{k}:")
            lines += [f"  - {json.dumps(str(i))}" for i in v]
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            lines.append(f"{k}: {v}")
        else:
            lines.append(f"{k}: {json.dumps(str(v))}")
    return "\n".join(lines + ["---", ""])


def _tag(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9_/-]", "-", str(s))


def strategy_md(name: str, x: dict, why: str, ctx: dict) -> str:
    d = x.get("detail") or {}
    meta = d.get("meta") or {}
    bt, mk = d.get("backtest") or {}, d.get("market") or {}
    fam = x.get("family") or meta.get("family") or ""
    tf = x.get("tf") or "1d"
    cat = ctx["cat_of"](fam, tf)
    st = _status(x)
    entry = ctx["entries"].get(name) or {}
    spr = _sprint_of(name, entry)
    noted = ctx["noted"]

    def nl(n):
        return link(n) if n in noted else f"`{n}`"

    fm = {"sharpe": round(float(x["sharpe"]), 2) if x.get("sharpe") is not None else None,
          "max_drawdown": round(float(x["dd"]), 3) if x.get("dd") is not None else None,
          "cagr": round(float(bt["cagr"]), 4) if bt.get("cagr") is not None else None,
          "vs_spy_per_year": round(float(mk["excess_cagr"]), 4) if mk.get("excess_cagr") is not None else None,
          "stage": st, "rule": fam, "category": cat, "timeframe": tf, "tested_on": x.get("src"),
          "tested_at": d.get("tested_at"),
          "tags": [f"stage/{_tag(st)}", f"kind/{_tag(x.get('kind') or 'other')}", f"tf/{_tag(tf)}",
                   f"why/{_tag(why)}"] + (["luck-flag"] if d.get("luck_flag") else [])}
    out = [_frontmatter(fm), f"# {name}", ""]
    if meta.get("description"):
        out += [f"> {_cell(meta['description'])}", ""]
    out.append(f"**{STAGE_LABEL.get(st, st)}** · rule {link(rule_note(fam), fam)} · category {link(cat_note(cat), cat)}"
               + (f" · {link(sprint_note(spr))}" if spr and spr in ctx["sprint_ids"] else "") + f" · bars {tf}")
    out.append("")
    rel = []
    if x.get("parent"):
        rel.append(f"- Bred from: {nl(x['parent'])}")
    parents = [p for p in entry.get("parents") or [] if isinstance(p, str)]
    if parents:
        rel.append("- Made from: " + ", ".join(nl(p) for p in parents))
    if x.get("partner"):
        rel.append(f"- Blended with: {nl(x['partner'])}")
    parts = _parts(meta)
    if parts:
        rel.append("- Blend of rules: " + ", ".join(link(rule_note(p), p) if p in ctx["rule_names"] else f"`{p}`"
                                                    for p in dict.fromkeys(parts)))
    kids = [k for k in ctx["children"].get(name, []) if k in noted]
    if kids:
        rel.append("- Children: " + ", ".join(link(k) for k in sorted(kids)[:30]))
    sim = [s for s in ctx["similar"].get(name, []) if s in noted and s != name]
    if sim:
        rel.append("- Moves like (monthly returns correlated 0.8+): " + ", ".join(link(s) for s in sorted(sim)[:15]))
    if rel:
        out += ["## Connections", *rel, ""]

    tests = d.get("tests") or {}
    out += ["## Verdict"]
    if tests:
        out.append(" · ".join(f"{TEST_LABEL.get(k, k)} {'✅' if v else '❌'}" for k, v in tests.items()
                              if k in TEST_LABEL and v is not None))
    for r in (d.get("reasons") or [])[:12]:
        out.append(f"- {_cell(r)}")
    if d.get("dsr") is not None:
        out.append(f"- Deflated Sharpe (chance it isn't luck): {_f(d['dsr'])}"
                   + (" ⚠️ luck flag" if d.get("luck_flag") else ""))
    out.append("")

    out += ["## Numbers", "| | |", "|---|---|",
            f"| Sharpe | {_f(x.get('sharpe'))} |", f"| Max drawdown | {_pct(x.get('dd'))} |"]
    for k, lab in (("cagr", "Yearly return"), ("total_return", "Total return"), ("volatility", "Volatility"),
                   ("trades", "Trades"), ("win_rate", "Win rate"), ("profit_factor", "Profit factor"),
                   ("years", "Years tested")):
        v = bt.get(k)
        if v is None:
            continue
        val = _pct(v) if k in ("cagr", "total_return", "volatility", "win_rate") else (
            str(int(v)) if k == "trades" else _f(v))
        out.append(f"| {lab} | {val} |")
    if mk.get("excess_cagr") is not None:
        out.append(f"| vs SPY per year | {_pct(mk['excess_cagr'], sign=True)} |")
    if mk.get("start"):
        out.append(f"| Backtest dates | {mk.get('start')} to {mk.get('end')} |")
    out.append("")

    mc, bd = d.get("monte_carlo") or {}, d.get("black_day") or {}
    if mc.get("simulations"):
        out += ["## Monte Carlo", f"- {int(mc['simulations']):,} reshuffled runs: {_pct(mc.get('profitable_pct'), 0)} "
                f"profitable, {_pct(mc.get('within_dd_pct'), 0)} stayed within the drawdown limit",
                f"- Total return, worst 5% / middle / best 5%: {_pct(mc.get('return_p5'), 0)} / "
                f"{_pct(mc.get('return_p50'), 0)} / {_pct(mc.get('return_p95'), 0)}",
                f"- Drawdown, typical / worst 5%: {_pct(mc.get('dd_p50'))} / {_pct(mc.get('dd_p95'))}"]
        out += [f"- {_cell(r)}" for r in (mc.get("reasons") or [])[:5]]
        out.append("")
    if isinstance(bd, dict) and bd.get("passed") is not None:
        out += ["## Crash days", f"- {'Passed' if bd['passed'] else 'Failed'}"
                + (f" across {bd['events_covered']} market crash events" if bd.get("events_covered") else "")]
        out += [f"- {_cell(r)}" for r in (bd.get("reasons") or [])[:8]]
        out.append("")
    yearly = d.get("yearly") or {}
    if yearly:
        out += ["## Year by year", "| Year | Return |", "|---|---|"]
        out += [f"| {y} | {_pct(v)} |" for y, v in sorted(yearly.items())]
        out.append("")

    fwd = (ctx["recs"].get(name) or {}).get("forward")
    if fwd:
        live = fwd.get("live") or {}
        out += ["## Forward test", f"- Started {fwd.get('start')}, 3-week review {fwd.get('review')}, "
                                  f"final {fwd.get('end')}",
                f"- Days live: {live.get('days', 0)}"
                + (f", return {_pct(live.get('total_return'))}" if live.get("total_return") is not None else "")]
        for k, v in sorted((fwd.get("checkpoints") or {}).items()):
            out.append(f"- {k}: {_cell(json.dumps(v)[:200])}")
        out.append("")

    out += ["## Settings"]
    if meta.get("symbols"):
        out.append("Markets: " + ", ".join(meta["symbols"]))
    if meta.get("overlays"):
        out.append("Overlays: " + ", ".join(map(str, meta["overlays"])))
    if meta.get("params"):
        prm = meta["params"]
        if isinstance(prm, dict) and isinstance(prm.get("parts"), list):
            body = "\n".join(json.dumps(p, default=str) for p in prm["parts"])
            rest = {k: v for k, v in prm.items() if k != "parts"}
            body += ("\n" + json.dumps(rest, default=str)) if rest else ""
        else:
            body = json.dumps(prm, default=str)
        out += ["```json", body[:4000], "```"]
    if meta.get("source"):
        out.append(f"Source: {_cell(meta['source'])}" + (f" ({meta['url']})" if meta.get("url") else ""))
    out += ["", f"_Why it has its own note: {why}. Tested on: {x.get('src')}._", ""]
    return "\n".join(out)


def _hist(vals: list[float]) -> list[str]:
    bins = [(-99, 0), (0, 0.5), (0.5, 0.8), (0.8, 1.0), (1.0, 1.2), (1.2, 99)]
    labels = ["below 0", "0 to 0.5", "0.5 to 0.8", "0.8 to 1.0", "1.0 to 1.2", "1.2 and up"]
    c = [sum(1 for v in vals if lo <= v < hi) for lo, hi in bins]
    mx = max(c) or 1
    return [f"| {lab} | {k:,} | {'█' * max(1 if k else 0, round(k / mx * 30))} |" for lab, k in zip(labels, c)]


def rule_md(fam: str, names: list[str], ctx: dict) -> str:
    rows = ctx["rows"]
    xs = [rows[n] for n in names]
    sh = [float(x["sharpe"]) for x in xs if x.get("sharpe") is not None]
    sh_sorted = sorted(sh)
    cats = Counter(ctx["cat_of"](fam, x.get("tf")) for x in xs)
    cat = cats.most_common(1)[0][0] if cats else "other"
    passed = [n for n in names if rows[n].get("st")]
    beat = sum(1 for x in xs if (_excess(x) or -1) > 0)
    fm = {"tested": len(names), "passed": len(passed), "best_sharpe": round(max(sh), 2) if sh else None,
          "category": cat, "tags": ["rule"]}
    out = [_frontmatter(fm), f"# {fam}", ""]
    doc = _rule_doc(fam) or ("Equal-risk or equal-weight mixes of two to four other tested ideas (evolution children, "
                             "network blends, random blends of market-beating ideas). Each strategy note lists the "
                             "rules it mixes." if fam == "blend" else "")
    info = ctx["rule_info"].get(fam) or {}
    if doc:
        out += [f"> {_cell(doc)}", ""]
    if info.get("summary") and info["summary"] != fam and (not doc or len(doc) < 40):
        out += [f"> {_cell(info['summary'])}", ""]
    if info.get("why"):
        out.append(f"Why it might work: {_cell(info['why'])}")
    if info.get("source"):
        out.append(f"Source: {_cell(info['source'])}" + (f" ({info['url']})" if info.get("url") else ""))
    out += ["", "Category: " + ", ".join(link(cat_note(c), c) for c, _ in cats.most_common()), ""]
    med = sh_sorted[len(sh_sorted) // 2] if sh_sorted else None
    out += ["## Summary", "| | |", "|---|---|", f"| Ideas tested | {len(names):,} |",
            f"| Passed every test | {len(passed):,} |", f"| Beat SPY per year | {beat:,} |",
            f"| Best Sharpe | {_f(max(sh) if sh else None)} |", f"| Median Sharpe | {_f(med)} |",
            "| Bar sizes | " + ", ".join(f"{k} {v:,}" for k, v in Counter(x.get('tf') or '1d' for x in xs).most_common()) + " |",
            "| Tested on | " + ", ".join(f"{k} {v:,}" for k, v in Counter(x.get('src') for x in xs).most_common()) + " |",
            "", "## Sharpe spread", "| Sharpe | Ideas | |", "|---|---|---|", *_hist(sh), ""]
    best = sorted(names, key=lambda n: (-(rows[n].get("sharpe") or -99), n))
    noted = [n for n in best if n in ctx["noted"]]
    out += ["## Strategies with their own note", "| Strategy | Sharpe | Max DD | vs SPY/yr | Status |", "|---|---|---|---|---|"]
    for n in noted[:200]:
        x = rows[n]
        out.append(f"| {tlink(n)} | {_f(x.get('sharpe'))} | {_pct(x.get('dd'))} | {_pct(_excess(x), sign=True)} | "
                   f"{STAGE_LABEL.get(_status(x), _status(x))} |")
    if len(noted) > 200:
        out.append(f"| ...and {len(noted) - 200} more (see tags) | | | | |")
    pages = ctx["pages"].get(fam) or []
    out += ["", "## Every idea tested with this rule",
            f"{len(names):,} ideas, best Sharpe first: " + ", ".join(link(p, f"page {i + 1}") for i, p in enumerate(pages)), ""]
    return "\n".join(out)


def list_pages(fam: str, names: list[str], ctx: dict) -> dict[str, str]:
    rows = ctx["rows"]
    best = sorted(names, key=lambda n: (-(rows[n].get("sharpe") or -99), n))
    total = max(1, (len(best) + PAGE_ROWS - 1) // PAGE_ROWS)
    pages = {}
    for i in range(total):
        title = f"{fam} - all {i + 1}" if total > 1 else f"{fam} - all"
        chunk = best[i * PAGE_ROWS:(i + 1) * PAGE_ROWS]
        out = [_frontmatter({"tags": ["all-tested"]}), f"# Every {fam} idea ({i + 1} of {total})", "",
               f"Back to {link(rule_note(fam), fam)}. Names in bold have their own note.", "",
               "| # | Strategy | Sharpe | Max DD | vs SPY/yr | Bars | Status | Markets |", "|---|---|---|---|---|---|---|---|"]
        for j, n in enumerate(chunk, i * PAGE_ROWS + 1):
            x = rows[n]
            meta = (x.get("detail") or {}).get("meta") or {}
            nm = f"**{n}**" if n in ctx["noted"] else n
            syms = ",".join(meta.get("symbols") or [])[:60]
            out.append(f"| {j} | {nm} | {_f(x.get('sharpe'))} | {_pct(x.get('dd'))} | {_pct(_excess(x), sign=True)} | "
                       f"{x.get('tf') or '1d'} | {'pass' if x.get('st') else 'fail'} | {syms} |")
        pages[title] = "\n".join(out) + "\n"
    return pages


def category_md(cat: str, fams: dict[str, list[str]], ctx: dict) -> str:
    rows = ctx["rows"]
    info = ctx["new_categories"].get(cat) or {}
    total = sum(len(v) for v in fams.values())
    passed = sum(1 for v in fams.values() for n in v if rows[n].get("st"))
    out = [_frontmatter({"tested": total, "passed": passed, "tags": ["category"]}), f"# {cat}", ""]
    if info.get("summary"):
        out += [f"> {_cell(info['summary'])}", ""]
    if info.get("why"):
        out.append(f"Why it might work: {_cell(info['why'])}")
    if info.get("source"):
        out.append(f"Source: {_cell(info['source'])}" + (f" ({info['url']})" if info.get("url") else ""))
    if info.get("sprint"):
        out.append(f"Invented in {link(sprint_note(info['sprint']))}.")
    worked = [s for s in ctx["sprints"] if cat in (s.get("categories") or [])
              or (s.get("new_category") or {}).get("category") == cat]
    if worked:
        out.append("Worked on in: " + ", ".join(link(sprint_note(s["id"])) for s in worked))
    out += ["", f"Home: {link('Home')}", "", "## Rules", "| Rule | Tested | Passed | Best Sharpe |", "|---|---|---|---|"]
    for fam, names in sorted(fams.items(), key=lambda kv: -len(kv[1])):
        sh = [rows[n]["sharpe"] for n in names if rows[n].get("sharpe") is not None]
        out.append(f"| {tlink(rule_note(fam), fam)} | {len(names):,} | {sum(1 for n in names if rows[n].get('st'))} | "
                   f"{_f(max(sh) if sh else None)} |")
    out.append("")
    return "\n".join(out)


def sprint_md(s: dict, ctx: dict) -> str:
    i = int(s["id"])
    new = (s.get("new_category") or {}).get("category")
    out = [_frontmatter({"started": s.get("started"), "tags": ["sprint"]}), f"# Sprint {i}", "",
           f"Started {s.get('started')} UTC. Categories: "
           + ", ".join(link(cat_note(c), c) for c in s.get("categories") or [])
           + (f". Invented category: {link(cat_note(new), new)}" if new else "") + ".", ""]
    for c, why in (s.get("why") or {}).items():
        out.append(f"- {c}: {_cell(why)}")
    rep = ROOT / "reports" / "sprints" / f"sprint_{i:04d}.md"
    if rep.exists():
        body = rep.read_text(encoding="utf-8")
        body = re.sub(r"^# .*\n", "", body, count=1)
        out += ["", "## Report", body.strip()]
    mine = sorted(n for n in ctx["noted"] if _sprint_of(n, ctx["entries"].get(n)) == i)
    if mine:
        out += ["", "## Strategies from this sprint with their own note", ", ".join(link(n) for n in mine[:300])]
    prev = [x["id"] for x in ctx["sprints"] if int(x["id"]) < i]
    nxt = [x["id"] for x in ctx["sprints"] if int(x["id"]) > i]
    out += ["", " · ".join(filter(None, [link(sprint_note(max(prev)), "previous sprint") if prev else "",
                                          link(sprint_note(min(nxt)), "next sprint") if nxt else "",
                                          link("Home")])), ""]
    return "\n".join(out)


def _strategy_table(names: list[str], rows: dict) -> list[str]:
    out = ["| Strategy | Rule | Sharpe | Max DD | vs SPY/yr |", "|---|---|---|---|---|"]
    for n in names:
        x = rows[n]
        out.append(f"| {tlink(n)} | {tlink(rule_note(x.get('family') or ''), x.get('family') or '-')} | {_f(x.get('sharpe'))} | "
                   f"{_pct(x.get('dd'))} | {_pct(_excess(x), sign=True)} |")
    return out


def home_md(ctx: dict) -> str:
    rows, pipe = ctx["rows"], ctx["pipeline"]
    by = defaultdict(list)
    for n in ctx["noted"]:
        by[_status(rows[n])].append(n)
    for k in by:
        by[k].sort(key=lambda n: (-(rows[n].get("sharpe") or -99), n))
    mt = pipe.get("multiple_testing") or {}
    src = Counter(x.get("src") for x in rows.values())
    out = [_frontmatter({"updated": pipe.get("updated"), "tags": ["home"]}), "# Auto Trader Brain", "",
           f"Every strategy idea the auto trader has tested, as linked notes. Rebuilt from the repo's results "
           f"(last pipeline update {pipe.get('updated')} UTC). Paper trading only.", "",
           "## Totals", "| | |", "|---|---|", f"| Ideas tested | {len(rows):,} |",
           f"| Tested in the cloud (live records) | {src.get('live', 0):,} |",
           f"| Tested in the cloud (archived) | {src.get('archive', 0):,} |",
           f"| Tested on the MacBook | {src.get('laptop', 0):,} |",
           f"| Passed every test | {sum(1 for x in rows.values() if x.get('st')):,} |",
           f"| Forward testing now | {len(by.get('forward_test', []))} |", f"| Approved | {len(by.get('approved', []))} |",
           f"| Trials counted by the luck check | {mt.get('trials', 0):,} |",
           f"| Sharpe a lucky idea could reach by chance | {_f(mt.get('sharpe_needed_to_beat_luck'))} |", "",
           "How to use it: open the graph view (left sidebar). Colours: green = forward testing / approved, "
           "blue = passed, orange = near miss, purple = rules, red = categories, yellow = sprints. Each rule note "
           "links to tables listing every idea tested with it (the \"All tested\" folder is hidden from the graph).", "",
           "## Categories", ", ".join(link(cat_note(c), c) for c in sorted(ctx["cat_rules"])), "",
           "## Sprints", ", ".join(link(sprint_note(s["id"])) for s in ctx["sprints"]) or "none yet", ""]
    for st, title in (("approved", "Approved"), ("forward_test", "Forward testing"), ("passed", "Passed every test"),
                      ("candidates", "Waiting to be tested")):
        if by.get(st):
            out += [f"## {title} ({len(by[st])})", *_strategy_table(by[st], rows), ""]
    near = sorted((n for n in ctx["noted"] if ctx["why"][n] == "near miss"),
                  key=lambda n: (-_score(rows[n]), -(rows[n].get("sharpe") or -99), n))[:50]
    if near:
        out += ["## Closest near misses (top 50; all of them are tagged #why/near-miss)", *_strategy_table(near, rows), ""]
    top_rules = sorted(ctx["rule_names"], key=lambda f: -len(ctx["rule_names"][f]))[:40]
    out += ["## Most tested rules", ", ".join(f"{link(rule_note(f), f)} ({len(ctx['rule_names'][f]):,})" for f in top_rules), ""]
    return "\n".join(out)


GRAPH = {
    "collapse-filter": False, "search": "-path:\"All tested\"", "showTags": False, "showAttachments": False,
    "hideUnresolved": True, "showOrphans": False, "collapse-color-groups": False,
    "colorGroups": [
        {"query": "tag:#stage/forward_test OR tag:#stage/approved", "color": {"a": 1, "rgb": 0x2EB82E}},
        {"query": "tag:#stage/passed", "color": {"a": 1, "rgb": 0x3399FF}},
        {"query": "tag:#why/near-miss", "color": {"a": 1, "rgb": 0xFF9933}},
        {"query": "tag:#rule", "color": {"a": 1, "rgb": 0x9966FF}},
        {"query": "tag:#category", "color": {"a": 1, "rgb": 0xFF4D4D}},
        {"query": "tag:#sprint", "color": {"a": 1, "rgb": 0xFFD11A}},
        {"query": "tag:#home", "color": {"a": 1, "rgb": 0xFFFFFF}}],
    "collapse-display": False, "showArrow": False, "textFadeMultiplier": -1, "nodeSizeMultiplier": 1.2,
    "lineSizeMultiplier": 0.6, "collapse-forces": False, "centerStrength": 0.5, "repelStrength": 12,
    "linkStrength": 1, "linkDistance": 250, "scale": 0.3, "close": False}


# ------------------------------------------------------------------ build
def build(out: Path = OUT, data: dict | None = None, zip_path: Path | None = None, vault: Path | None = None) -> dict:
    """Writes the vault to `vault` (default dist/obsidian/Auto Trader Brain). Only the generated folders are replaced;
    .obsidian settings and "My notes" (or any other folder) are left alone."""
    data = data or load()
    rows = data["rows"]
    try:
        from .sprint import _lookup
        lookup = _lookup()
    except Exception:  # noqa: BLE001
        lookup = {}
    cache: dict = {}

    def cat_of(fam, tf):
        k = (fam, tf if tf and tf != "1d" else "1d")
        if k not in cache:
            cache[k] = _category(fam, tf, lookup)
        return cache[k]

    why = choose(rows, data["recs"])
    rule_names: dict[str, list] = defaultdict(list)
    for n, x in rows.items():
        rule_names[x.get("family") or "unknown"].append(n)
    cat_rules: dict[str, dict] = defaultdict(lambda: defaultdict(list))
    for fam, names in rule_names.items():
        for n in names:
            cat_rules[cat_of(fam, rows[n].get("tf"))][fam].append(n)
    for s in data["sprints"]:                               # categories a sprint picked show up even if empty
        for c in list(s.get("categories") or []) + [(s.get("new_category") or {}).get("category")]:
            if c:
                cat_rules.setdefault(c, defaultdict(list))
    children: dict[str, list] = defaultdict(list)
    for n, x in rows.items():
        for k in ("parent", "partner"):
            if x.get(k):
                children[x[k]].append(n)
    similar: dict[str, list] = defaultdict(list)
    for e in (data["net"] or {}).get("edges") or []:
        if e.get("type") == "similar":
            similar[e["s"]].append(e["t"])
            similar[e["t"]].append(e["s"])
    rule_info: dict[str, dict] = {}
    best_info: dict[str, int] = {}

    def offer(fam, summary, why_, source, url):
        """Keep the most original description of a rule: a published source with a link beats a generated variation."""
        if not fam or fam == "blend":
            return
        summary = str(summary or "").split(" | ")[0].strip()
        text = f"{summary} {source or ''}".lower()
        sc = (3 if url else 0) + (2 if source and not any(w in text for w in ("variation", "mutation", "sprint", "random", "laptop", "idea space", "autogen")) else 0) \
            + (1 if summary and summary != fam and len(summary) > 30 else 0) + (1 if why_ else 0)
        if sc > best_info.get(fam, -1):
            best_info[fam] = sc
            rule_info[fam] = {"summary": summary, "why": why_, "source": source, "url": url}

    for e in data["entries"].values():
        offer(e.get("family"), e.get("summary"), e.get("why"), e.get("source"), e.get("url"))
    for x in rows.values():
        if best_info.get(x.get("family"), -1) >= 7:
            continue
        m = (x.get("detail") or {}).get("meta") or {}
        offer(x.get("family"), m.get("description"), None, m.get("source"), m.get("url"))
    pages = {}
    for fam, names in rule_names.items():
        total = max(1, (len(names) + PAGE_ROWS - 1) // PAGE_ROWS)
        pages[fam] = [f"{fam} - all {i + 1}" if total > 1 else f"{fam} - all" for i in range(total)]

    ctx = {"rows": rows, "recs": data["recs"], "entries": data["entries"], "pipeline": data["pipeline"],
           "sprints": sorted(data["sprints"], key=lambda s: int(s.get("id", 0))),
           "sprint_ids": {int(s["id"]) for s in data["sprints"] if s.get("id") is not None},
           "new_categories": data["new_categories"], "noted": set(why), "why": why, "cat_of": cat_of,
           "children": children, "similar": similar, "rule_info": rule_info, "pages": pages,
           "rule_names": rule_names, "cat_rules": cat_rules}

    vault = Path(vault) if vault else out / VAULT_NAME
    vault.mkdir(parents=True, exist_ok=True)
    for g in GENERATED:                                     # rebuild generated parts; keep the person's own notes
        p = vault / g
        if p.is_dir():
            shutil.rmtree(p)
        elif p.exists():
            p.unlink()
    files = 0

    def write(rel: str, text: str):
        nonlocal files
        p = vault / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        files += 1

    write("Home.md", home_md(ctx))
    for n in sorted(why):
        sub = {"approved": "Approved", "forward_test": "Forward testing", "passed": "Passed",
               "candidates": "Waiting"}.get(_status(rows[n]), "Near misses and best of rule")
        write(f"Strategies/{sub}/{_safe(n)}.md", strategy_md(n, rows[n], why[n], ctx))
    for fam, names in rule_names.items():
        write(f"Rules/{_safe(rule_note(fam))}.md", rule_md(fam, names, ctx))
        for title, text in list_pages(fam, names, ctx).items():
            write(f"All tested/{_safe(fam)}/{_safe(title)}.md", text)
    for cat, fams in cat_rules.items():
        write(f"Categories/{_safe(cat_note(cat))}.md", category_md(cat, fams, ctx))
    for s in ctx["sprints"]:
        write(f"Sprints/{sprint_note(s['id'])}.md", sprint_md(s, ctx))

    obs = vault / ".obsidian"
    obs.mkdir(exist_ok=True)
    if not (obs / "graph.json").exists():
        (obs / "graph.json").write_text(json.dumps(GRAPH, indent=1))
    if not (obs / "app.json").exists():
        (obs / "app.json").write_text(json.dumps({"userIgnoreFilters": [], "showFrontmatter": False}, indent=1))
    mine = vault / "My notes"
    if not mine.exists():
        mine.mkdir()
        (mine / "Read me.md").write_text("Notes you write here are kept when the vault is refreshed. Everything "
                                         "else is rebuilt from the auto trader's results.\n", encoding="utf-8")
    summary = {"vault": str(vault), "files": files, "strategies_tested": len(rows), "strategy_notes": len(why),
               "rules": len(rule_names), "categories": len(cat_rules), "sprints": len(ctx["sprints"])}
    if zip_path:
        zip_path = Path(zip_path)
        zip_path.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
            for p in sorted(vault.rglob("*")):
                if p.is_file() and not p.relative_to(vault).parts[0] == "My notes":
                    z.write(p, Path(VAULT_NAME) / p.relative_to(vault))
            for p in sorted(mine.rglob("*")):               # only the starter note, never the person's own
                if p.name == "Read me.md":
                    z.write(p, Path(VAULT_NAME) / p.relative_to(vault))
        summary["zip"] = str(zip_path)
        summary["zip_mb"] = round(zip_path.stat().st_size / 1e6, 1)
    return summary
