# Auto Trader — notes for Claude

Alpaca **paper** trading bot. Pipeline: `strategies/candidates/` → backtest + Monte Carlo + black-day
(GitHub Action `pipeline.yml`) → `strategies/forward_test/` (3 weeks, virtual sleeve + paper orders)
→ `strategies/approved/` (regime combiner allocates) or `strategies/rejected/`.

## Hard rules
- Paper only. Never set `trading.paper: false`, never add to `live_approved`, never touch live keys
  unless Jaylen explicitly says "go live" for a named strategy in the project thread.
- Never commit secrets. Keys live in GitHub Actions secrets `ALPACA_API_KEY` / `ALPACA_SECRET_KEY`.
- Never loosen pass thresholds in `config/settings.yaml` to get a strategy through.
- Don't edit files in `state/` by hand; the Actions write them.

## Daily research routine
1. `git pull`. Read `research/log.jsonl` and every file in `strategies/*/` so you don't repeat ideas.
2. Search the web for 1–3 NEW, testable, daily-bar strategy ideas for liquid US ETFs (SSRN, arXiv q-fin,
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
7. Report: ideas added, yesterday's verdicts, any new rundowns in `reports/`, any strategy approved,
   and anything the kill switch / risk notes in `state/account.json` show.

## Commands
`python -m autotrader pipeline | trade [--dry-run] | backtest <file> | dashboard | serve | kill | unkill | status`
