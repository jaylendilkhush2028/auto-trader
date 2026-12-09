"""Keep other writers' new ideas when the pipeline pushes its results (scripts/push_results.sh).

The pipeline rewrites research/backlog.jsonl (verdicts, archiving, new ideas) while other writers (the 2-hour
research sprints, daily research sessions) may push new ideas to the same file. On 2026-12-09 05:25 UTC a
`git pull --rebase -X ours` resolved that clash toward the other writer and silently dropped a whole run's results.
Now the pipeline's commit wins every conflict (it holds the verdicts), and this step then adds back whatever the
other writers added since the run started: backlog ideas by name, and new lines of the append-only logs.
"""
from __future__ import annotations

import json
import subprocess

from .config import ROOT

APPEND_ONLY = ["research/log.jsonl", "research/backlog_archive.tsv", "research/ml_log.jsonl",
               "research/sprints/sprints.jsonl"]


def _show(ref: str, path: str) -> str:
    r = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def _names(text: str) -> dict:
    out = {}
    for line in text.splitlines():
        if line.strip():
            try:
                out[json.loads(line)["name"]] = line
            except (ValueError, KeyError):
                continue
    return out


def merge(base: str, upstream: str) -> dict:
    """base = the commit the run started from; upstream = origin/main the pipeline commit was rebased onto."""
    report = {}
    path = ROOT / "research" / "backlog.jsonl"
    before, up = _names(_show(base, "research/backlog.jsonl")), _names(_show(upstream, "research/backlog.jsonl"))
    ours_text = path.read_text() if path.exists() else ""
    ours = _names(ours_text)
    new = [line for n, line in up.items() if n not in before and n not in ours]
    if new:
        # ids must stay unique: renumber the added ideas after the pipeline's highest id
        top = max([json.loads(x).get("id", 0) for x in ours.values()] + [0])
        lines = []
        for line in new:
            e = json.loads(line)
            if e.get("id", 0) <= top or any(e.get("id") == json.loads(x).get("id") for x in lines):
                top += 1
                e["id"] = top
            lines.append(json.dumps(e))
            top = max(top, e.get("id", 0))
        path.write_text(ours_text + ("" if ours_text.endswith("\n") or not ours_text else "\n") + "\n".join(lines) + "\n")
    report["research/backlog.jsonl"] = len(new)
    for rel in APPEND_ONLY:
        p = ROOT / rel
        b, u = set(_show(base, rel).splitlines()), _show(upstream, rel).splitlines()
        cur = p.read_text() if p.exists() else ""
        have = set(cur.splitlines())
        add = [x for x in u if x not in b and x not in have and x.strip()]
        if add:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(cur + ("" if cur.endswith("\n") or not cur else "\n") + "\n".join(add) + "\n")
        report[rel] = len(add)
    return report
