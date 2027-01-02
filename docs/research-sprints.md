# 6-hour research sprints

Jaylen, 2026-12-09: pick 3 categories to target, shoot hundreds of strategies in each, report every sprint,
and in the next hour make 10% of all strategies tested come from a brand-new category Claude thinks could work.

Code: `autotrader/sprint.py` (picking, variations, report) and `autotrader/sprint_families.py` (the invented rules).
Schedule: once a day at 12:36 UTC (was every 2, then 6 hours). Extra back-to-back sprints run when Jaylen asks.
Settings: `sprint:` in `config/settings.yaml`. Log: `research/sprints/sprints.jsonl`. Reports: `reports/sprints/`.

## What one sprint does
- **Hour 1** (start of each 6-hour sprint): 3 target categories. The 2 whose best tested ideas came closest to the pass line (Sharpe >= 1,
  drawdown <= 20%, beat SPY) plus the least explored one (at least 20 tested); categories used in the last 2
  sprints are skipped. Each gets hundreds of NEW variations of its best ideas (about a quarter of an hour of
  laptop testing each, 300 minimum) plus up to 100 hourly/minute variations where the category has intraday rules.
- **Hour 2**: the invented category's ideas carry `hold_until` (start + 60 min), `share` 0.10 and `share_until`
  (start + 120 min). In that hour the laptop tester and the pipeline fill 10% of every batch with them.
- Every idea is run-checked, de-duplicated by signature against the backlog, the archive and every laptop result,
  and counts as a trial in the luck check. Pass rules are the pipeline's own and are never changed here.
- Daily ideas sit at priority 5 (the laptop takes the back of the queue) or 1 if the laptop is off; while the
  laptop has pushed nothing for an hour, `backlog.fill()` treats priority-5 sprint ideas as priority 1; intraday
  ideas at priority 1 (Actions takes the front).

## The scheduled session (every 6 hours)
1. Clone/pull main. `pip install -r requirements.txt`.
2. Invent ONE new category not in `sprint.categories()` (check `python -m autotrader sprint status`,
   `research/log.jsonl`, `autotrader/families.py`): a rule with an economic reason, ideally a published source.
   Add it to `autotrader/sprint_families.py`: an `@family` function (no look-ahead, |weights| <= 1, trade only
   `trade_symbols`), a sampler with a grid of at least a few thousand settings, and a `NEW_CATEGORIES` entry
   (families, sprint number, summary, why, source, url). Use only ETFs the laptop has data for (liquid US ETFs).
3. `python -m pytest -q tests/test_sprint.py` (look-ahead test covers the new rule automatically).
4. `python -m autotrader sprint run --new-category <name>`: prints the last sprint's report and queues the next.
5. Before pushing, wait until no `pipeline.yml` run is in progress or queued (it rewrites research/backlog.jsonl).
   Commit code + `research/` + `reports/sprints/` to main. Use `[skip ci]` in the message unless code changed
   (a code change must run CI; the push then also starts a pipeline run, which is fine).
6. Post a short report to the project: last sprint's table (queued / tested / passed / best per category, the
   new category's share of its hour), this sprint's 3 categories and the new one, and any pass.
