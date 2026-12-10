# Auto Trader — notes for Claude

Alpaca **paper** trading bot. Pipeline: `strategies/candidates/` → backtest + Monte Carlo + black-day
(GitHub Action `pipeline.yml`) → `strategies/forward_test/` (up to 2 months, each in its own virtual $100k paper account fed by real
market data, whole-share fills + costs, no broker orders unless `forward_test.real_orders`:
3-trading-day check marks a failure but keeps running; 3-week review pulls failures out, passes keep running;
2-month final decides approved/rejected; rundowns at 3 weeks and at the end)
→ `strategies/approved/` (regime combiner allocates) or `strategies/rejected/`.

## Hard rules
- Paper only. Never set `trading.paper: false`, never add to `live_approved`, never touch live keys
  unless Jaylen explicitly says "go live" for a named strategy in the project thread.
- Never commit secrets. Keys live in GitHub Actions secrets `ALPACA_API_KEY` / `ALPACA_SECRET_KEY`.
- Never loosen pass thresholds in `config/settings.yaml` to get a strategy through.
- Don't edit files in `state/` by hand; the Actions write them.

## Beat-the-market rule (Jaylen, 2026-12-08, standing)
- A strategy passes only if, over its own backtest dates, its total return is positive AND above SPY
  buy-and-hold (`backtest.market_check`, `backtest.pass.must_beat_benchmark`). It is part of the Backtest test
  (`tests.market` too). Every run re-checks forward tests and approved strategies and pulls any that fail.
- Leveraged-ETF ideas (`leverage` field in the backlog) only run when `research_queue.max_etf_leverage` allows
  (Jaylen, 2026-12-09: 3 = 2x and 3x allowed).
- Never run dry (Jaylen, 2026-12-09: "just keep finding more strats"): `autotrader/autogen.py` refills the queue
  with variations of tested ideas when fewer than `refill_below` are queued. Chained runs stop at
  `research_queue.daily_minutes` of Actions time per UTC day so trading workflows keep their free minutes.
- Testing mix (Jaylen, 2026-12-09): `research_queue.mix` = 1/3 minute (1m/5m/15m), 1/3 hourly (30m/1h), 1/3 daily.
  Intraday backlog entries carry `timeframe` + `rule` (an `intraday_rules.RULES` key), names `gi_*`/`auto*_intraday_*`.
  Evolution, network and random blends use daily ideas only; autogen varies intraday ones.
- `autogen.random_blends`: random blends of 2-4 SPY-beating daily ideas (`mix*` names) every run.

## Archive (file sizes, 2026-12-09)
- `autotrader/archive.py` runs at the end of every pipeline run: rejected backlog ideas that aren't among the best
  (`archive.keep_notable` / `keep_per_bucket`) move to `state/archive/<UTC time>.jsonl.gz` (entry + record + slim
  result), and their live record, result file and strategies/rejected file are removed. `research/backlog_archive.tsv`
  (id, name, signature, file) and `pipeline.json["archive"]` keep duplicate checks and the deflated-Sharpe trial count
  exact. Use `backlog.taken()` for dedupe/ids, `archive.read(name)` to look one up. `state/dashboard.json` is not
  committed (the dashboard workflow rebuilds it).
- Storage watch (`autotrader/storage.py`, `storage:` in settings, every run before the archive): measures repo size
  (GitHub API, history included), committed live files, biggest file, archive. Archived clear rejects lose their full
  result after 30 days (entry/record/trial count stay). At 90% of any limit: alert Jaylen + tight mode (fewer live
  rejects, harder pruning) until under 80%. Testing never stops. Repo history only shrinks via an R2 offload or a
  history reset: ask Jaylen before either.

## Re-run backtests for charts (Jaylen, 2026-12-10)
- Archived and MacBook ideas keep only summary numbers. `autotrader/replay.py` + `.github/workflows/replay.yml` re-run
  their backtest from the stored recipe and keep a compact chart copy in `state/replays/<UTC time>.jsonl.gz` (only that
  workflow writes there); the site build merges it into the idea's detail file. Display only: never a verdict.
  Triggers: dashboard button -> issue `[backtest] <name>` (owner only), daily for the best ideas without charts
  (`replay:` in settings, capped by `max_kept`), or by hand. The page loads only `dashboard.json` up front; the
  158k+ list (`network_all.json`) loads on demand. Keep new heavy views lazy.

## Pushing pipeline results (2026-12-09)
- `scripts/push_results.sh` (pipeline.yml "Commit results"): the pipeline's commit wins every rebase conflict (no rename
  detection), then `python -m autotrader merge-upstream` adds back backlog ideas (by name) and append-only log lines
  other writers pushed during the run. The old `pull --rebase -X ours` dropped a whole run's results on 2026-12-09.
  Other writers of `research/backlog.jsonl` should only append new ideas; status changes they make to existing
  entries are overwritten by the next pipeline push.

## 6-hour research sprints (Jaylen, 2026-12-09; every 6 hours since 2026-12-10)
- `autotrader/sprint.py`, procedure in `docs/research-sprints.md`, run by a scheduled Claude session every 6 hours (Jaylen chose 6 over 2 on 2026-12-10 to save weekly usage):
  report the last sprint (`reports/sprints/`), pick 3 categories (2 closest to passing + least explored), queue
  hundreds of new variations in each (names `sp<id>_*`, `origin: "sprint"`), and invent one new category
  (rule + sampler + `NEW_CATEGORIES` in `autotrader/sprint_families.py`) whose ideas wait an hour (`hold_until`)
  and then fill 10% of every laptop / pipeline batch until `share_until`. Log: `research/sprints/sprints.jsonl`.

## Look-ahead guard + re-tests after bug fixes (2026-12-10)
- `intraday.looks_ahead()` runs inside every intraday backtest: weights on the last 60 sessions must not change when
  the data is cut at three times of day. A rule that fails is rejected ("looks ahead"). Background: auto46905
  (momentum_last, first 180 / hold 480) showed Sharpe 5.9 / 517%/yr because a hold window longer than the rest of
  the day traded the morning on the noon signal; the old code makes Sharpe ~7 on random prices.
- `autotrader/retest.py`: when a bug that produced bad numbers is fixed, add it to `FIXES`; the next pipeline run
  puts every affected idea (live or archived) back at the front of the queue once (`pipeline.json["retests"]`).

## Strategy backlog (500-idea queue)
- `research/backlog.jsonl` is a queue of ideas: one published rule (`family` in `autotrader/families.py`)
  applied to one set of ETFs with the source's own settings, plus optional overlays. Built by
  `research/backlog_seed.py` (re-running only adds new names; it never resets statuses).
- Every pipeline run calls `backlog.fill()`: it writes the next `research_queue.batch_size` queued ideas into
  `strategies/candidates/` as small generated files, logs them in `research/log.jsonl`, and after testing
  copies verdicts back into the backlog (`status`, `result`). No manual step needed.
- Multiple-testing guard: `state/pipeline.json` -> `multiple_testing` holds the trial count and the Sharpe
  expected from luck alone; every record gets a deflated Sharpe (`dsr`). A pass with `dsr` < 0.95 gets
  `luck_flag: true` and a history note. It is reported, not a gate (Jaylen decides if it becomes one).
- Generated files are named after the backlog entry; never use the `ml_` prefix (the ML generator owns it).
- Continuous cycle (Jaylen, 2026-12-07: "test hundreds until you find 10 that work"): after each run,
  `python -m autotrader continue` decides whether pipeline.yml re-dispatches itself right away. Jaylen wants it
  to keep running ideas through however many pass (`research_queue.target_passes: 0` = never stop on passes); it stops when nothing is queued, or after
  `max_chained_runs_per_day` (12) runs in a UTC day to stay inside free Actions minutes.
- Evolution (`autotrader/evolve.py`): after each run the 8 best rejected ideas (Sharpe >= 0.6) get up to
  8 children each (risk overlays, blends with an unrelated near-miss, sibling markets, weekly rebalancing,
  small parameter steps), queued first. `parent` / `generation` fields trace lineage; max 3 generations.
  Every child counts as a trial in the deflated-Sharpe check.

- Map view "Everything tested" (`autotrader/network_all.py`): `dashboard_data.site()` writes `network_all.json` (every idea from
  live records + `state/archive/` + `state/laptop/batches/`, column table, best Sharpe first), loaded only when that view
  opens; deterministic spiral islands per kind, no links. Display only.
- Strategy network (`autotrader/network.py`, dashboard section "How the strategies connect"): nodes = strategies,
  edges = bred-from, blended-with, and monthly-return correlation >= 0.8. After each run it queues up to
  `network.proposals_per_run` equal-risk blends of two tested ideas (Sharpe >= 0.6, different rules, correlation <= 0.3),
  ranked by estimated blend Sharpe; names start `net`, `origin: "network"`. Writes `state/network.json`. Not a gate.

- Idea space (`autotrader/ideaspace.py`, Jaylen 2026-12-09: "up to a million strats ... top 10k most common, slightly
  adjust ... never recycled"): every published base rule (backlog + archive seeds) x markets x one setting step/option
  x exit overlays x bar sizes (~22M ideas). Each run `draw()` queues `research_queue.idea_space.per_run` never-tested
  ideas (`ix*` names, origin "ideaspace", priority 3) split by the mix: the 10k most common first (rules take turns),
  then slight adjustments of the best bases; max 1/8 of a bucket per rule. Dedupe by signature against backlog,
  archive and laptop results. The MacBook tester draws half its own new ideas from it.

## Obsidian vault (Jaylen, 2026-12-10)
- `autotrader/obsidian.py` (`python -m autotrader obsidian [--vault DIR] [--zip FILE]`) writes every result as an
  Obsidian vault: Home -> categories -> rules -> strategy notes (passes, forward tests, waiting, best 10 per rule,
  1,000 closest near misses, their parents), linked by rule, category, sprint, bred-from, blended-with, "moves like".
  The long tail is listed unlinked in "All tested/" pages (hidden from the graph). Display only.
- pipeline.yml uploads the zip to release `obsidian-brain` every run (no repo-size cost). Jaylen's Mac refreshes
  "~/Desktop/The thing" with `scripts/obsidian_sync.sh`; only generated folders are replaced ("My notes" kept).

## Intraday strategies (hourly / minute)
- Set `timeframe = "1h"` (or "30m", "15m", "5m", "1m") on a strategy; `data` then holds regular-hours bars
  in New York time. Helpers (session open, previous close, VWAP, last-bar mask) are in `autotrader/intraday.py`.
- Engine: signal at bar close, fill at the NEXT bar's open; `flat_overnight` (default True) exits at the close
  via MOC. Costs per fill from `intraday.costs` (half spread + slippage + fees, per symbol tier); 2x-cost Sharpe
  reported. Bar P&L is compounded into daily returns, so every test and threshold is the same as daily.
- Data: Alpaca SIP bars back to 2016 with keys; without keys Yahoo (~2 years hourly, 60 days 5-30m, 7 days 1m),
  cached and merged. An intraday idea whose only failure is the 5-year history rule waits in candidates.
- Reusable intraday rules live in `autotrader/intraday_rules.py` (momentum_last, noise_area, orb, periodicity,
  overnight_hold, gap_fade, vwap_trend). Add a variant to `SEEDS` and run `python -m autotrader intraday-seed`
  (writes `strategies/candidates/id_*.py` + research log lines; skips names already in any stage).
- Forward tests: `python -m autotrader intraday` (hourly Actions workflow `intraday.yml`). Minute strategies run on
  Jaylen's own computer: `python -m autotrader intraday --forever --sync` (setup guide kept in the project files);
  repo variable `INTRADAY_RUNNER=local` turns the Actions job off so only one writer updates
  `state/intraday_ledger.json` (trade.yml never touches it).

## MacBook tester (Jaylen, 2026-12-09)
- `autotrader/laptop.py`, run by launchd on Jaylen's MacBook from `~/auto-trader` (`scripts/laptop.sh start|stop|status`,
  setup guide kept in the project files, not the repo). Backtests daily ideas nonstop: the back of the backlog queue, then its own autogen
  variations (`lap_*`). No keys, no orders. Settings: `laptop:` in config/settings.yaml.
- It commits only `state/laptop/` (every 10 minutes, then deletes local copies once GitHub has them; trims local git history daily); nothing else may write
  there. `laptop.absorb()` runs at the start of each pipeline run: rejects are marked in the backlog, passes go to
  the front of the queue and are re-tested in Actions. Laptop tests count as trials in the luck check.
- It restarts itself within an hour of any change to `autotrader/`, `config/` or `requirements.txt` on main.

## Daily research routine
1. `git pull`. Read `research/log.jsonl` and every file in `strategies/*/` so you don't repeat ideas.
   Also read `research/backlog.jsonl` (queued + tested ideas, with results) and `multiple_testing` in
   `state/pipeline.json`. When fewer than 100 ideas are `queued`, add new ones: new families in
   `autotrader/families.py` + entries via `research/backlog_seed.py`, or hand-written candidates.
2. Search the web for 1–3 NEW, testable strategy ideas (daily or intraday bars) for liquid US ETFs (SSRN, arXiv q-fin,
   Quantpedia, Alpha Architect, Allocate Smartly, QuantifiedStrategies, Robot Wealth, books/papers).
   Prefer ideas with a stated economic reason and published out-of-sample evidence.
3. Implement each as `strategies/candidates/<snake_name>.py` by copying `strategies/_template.py`.
   Weights decided at close t are traded at t+1 automatically. No `.shift(-n)`, no future data,
   |weights| sum ≤ 1. Reuse `autotrader/indicators.py` helpers.
4. Append one JSON line per idea to `research/log.jsonl`:
   `{"date","name","summary","source","url","status":"queued for testing"}`.
5. `python -m pytest -q tests` must pass (the no-look-ahead test covers new strategies).
6. Commit to `main` and push. The push triggers the pipeline Action, which backtests on real data
   (this sandbox can't reach market data). Next day, check `state/pipeline.json` for the verdicts.
7. Report: ideas added, yesterday's verdicts, backlog progress (queued / tested), trial count and any luck flags, any new rundowns in `reports/`, any strategy approved,
   and anything the kill switch / risk notes in `state/account.json` show.

## Jaylen's 50 categories (2026-12-09)
- Each category maps to a rule (map kept in the project files, not the repo). Price action / ICT-SMC / indicator rules live in
  `autotrader/price_action.py` (daily families, also intraday as `pa_<name>`; exact swing/FVG/zone definitions,
  swing points only used k bars after they form). Session rules (Silver Bullet, Judas swing, Power of Three,
  previous-day high/low, Williams volatility breakout, VWAP bands, Market/Volume Profile value area) live in
  `autotrader/intraday_rules_extra.py`. Backlog entries come from `research/backlog_seed_categories.py`
  (`category_list: "jaylen_50"`). HFT, market making and DCA are documented as not testable, not faked.

## Jaylen's 500 categories (2026-12-09)
- Categories 51-500 map to rules or to a reason they can't be tested (options, futures/crypto,
  order flow/L2, news/NLP, single-stock events, non-US sessions, execution algos; martingale refused).
  Rules: `autotrader/indicator_rules.py` (MA kinds/modes, 22 oscillators, exit/sizing overlays),
  `pattern_rules.py` (chart patterns, harmonics, Fibonacci, bar breakouts), `flow_rules.py` (VSA, Wyckoff, ICT zones,
  liquidity pools, SMT, volume profile, VRP), `stat_rules.py` (OU, Kalman, HMM, Markov, Bayes, Q-learning,
  walk-forward scikit-learn models), session extras in `intraday_rules_extra.py`. Backlog: `research/backlog_seed_500.py`
  (`category_list: "jaylen_500"`, `c5_*` names).

## Dashboard-built strategies, AI chat
- Jaylen builds strategies in the dashboard's "Build a strategy" tab -> GitHub issue `[strategy] ...` ->
  `build_strategy.yml` -> `strategies/candidates/user_<name>.py` (a `CustomStrategy` holding a JSON spec,
  rules in the Pine-like language of `autotrader/custom.py`). The `user_` prefix belongs to them; don't use it
  for generated ideas. Same pipeline and thresholds as everything else.
- AI chat + plain-words builder run in `worker/index.js` on Workers AI (binding, no key). Keep answers grounded
  in the context the page sends; never add live-trading actions to it.

## Trading job (trade.yml)
- Own concurrency group `trader`, so it never waits behind a pipeline run. Fires every 10 min 19:05-20:55 UTC on
  weekdays (GitHub cron can be late or skipped); `autotrader/trade_gate.py` (stdlib only) lets a scheduled run
  through only 15:15-15:57 New York time and only if `account.json` -> `last_run.traded_day` isn't today.
- It is the only writer of `state/ledger.json`, `account.json`, `equity_history.json`, `risk.json`; the pipeline
  reads the ledger but never saves it (the trader closes accounts of strategies that left). Its push re-applies
  those files on the latest main (alerts.json is merged), so no rebase conflicts.

## Commands
`python -m autotrader pipeline | trade [--dry-run] | backtest <file> | dashboard | serve | kill | unkill | status`
