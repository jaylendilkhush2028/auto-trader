# Auto Trader

An Alpaca **paper-trading** bot that finds, tests and combines trading strategies on its own.

```
research (daily)  ->  candidates/  ->  backtest + Monte Carlo + black-day  ->  forward_test/ (3 weeks paper)
                                              | fail                               | pass         | fail
                                              v                                    v              v
                                          rejected/                            approved/      rejected/
                                                                                   |
                                                       regime combiner (trend x volatility) allocates capital
```

## The tests a strategy must pass

| Stage | Rule (edit in `config/settings.yaml`) |
|---|---|
| Backtest | ≥5 yrs daily data, after 1bp commission + 2bp slippage per side: return > 0, Sharpe ≥ 1.0, max drawdown ≤ 20%, ≥ 100 trades |
| Monte Carlo | 1,000 block-bootstrapped paths: ≥95% profitable and ≥95% stay within 20% drawdown |
| Black day | 2015 flash crash, Volmageddon, Q4 2018, COVID, 2022, Aug 2024, Apr 2025 tariffs: no day worse than −5%, no event worse than −15% |
| Forward test | 21 days on the paper account (10% sleeve each): drawdown ≤ 8%, no day worse than −5%, return not >2σ below backtest expectation. A rundown is written to `reports/`. |

## The combiner
Each day the regime detector labels the market `bull/bear` (SPY vs 200-day SMA) × `calm/volatile`
(20-day vol vs its 1-year median). Approved strategies get capital in proportion to their backtested
Sharpe **in the current regime** (max 50% each). A strategy is benched if its live drawdown passes 10%
or its 60-day live Sharpe turns negative, and it comes back when that clears.

## Guardrails
- **Paper only.** Live needs `trading.paper: false` + the strategy listed in `live_approved` + env
  `ALPACA_LIVE_CONFIRM=I_UNDERSTAND`. All three are off.
- **Daily loss limit:** account down 3% on the day → kill switch trips and positions are flattened.
- **Position caps:** max 20% of equity per symbol, max 100% gross (no leverage).
- **Kill switch:** add a file named `KILL_SWITCH` to the repo root (on GitHub: *Add file → Create new file*),
  or run `python -m autotrader kill`. Delete it / `unkill` to resume.

## Setup: add your Alpaca paper keys
1. Log in at https://app.alpaca.markets, switch to **Paper Trading**, open **API Keys**, generate a key.
2. In this repo on GitHub: **Settings → Secrets and variables → Actions → New repository secret**.
   Add `ALPACA_API_KEY` and `ALPACA_SECRET_KEY`.
3. Done. Until keys exist, everything runs in simulated mode (virtual ledgers, no orders).

## Schedules (GitHub Actions)
- `trade.yml`: weekdays ~25 min before the close, rebalances the paper account.
- `pipeline.yml`: weekdays after the close, and whenever a new candidate is pushed.
- Daily research: a scheduled Claude session adds new candidates (see `CLAUDE.md`).
- `ml_generator.yml`: weekdays 21:41 UTC, the neural-net generator (below) adds `ml_*` candidates.

## ML strategy generator (`autotrader/ml/`)
A small neural network (pure numpy) that designs its own strategies. Each weekday run samples
random designs: what to trade (one ETF, US equity indices, sectors, or a multi-asset set), which
features (momentum, reversal, trend, volatility, volume, market, cross-sectional rank), network size,
prediction horizon (1/5/10/21 days) and trading rule (long/flat timing or top-k rotation, optional
vol targeting).

Evaluation on unseen, randomized dates, without leaking the future:
- **Randomized purged CV.** The research period is cut into 8 blocks; each fold tests on a random
  pair of blocks and trains on the rest. Training rows whose outcome overlaps a test block are
  removed (purge), and so are the days right after it (embargo). Plain random-day shuffles are not
  used: neighbouring days share information, so they would leak the answer.
- **Random walk-forward windows.** Random 1-year test windows trained only on earlier data.
- **Untouched holdout.** The latest ~2 years are never used in CV. Only the top 2 designs per run
  get one look at it; `state/ml/generator.json` counts every look.
- Survivors are written to `strategies/candidates/ml_*.py`. Their `weights()` retrain the network
  every quarter on past data only, so the pipeline backtest is itself out-of-sample. They then face
  the same backtest, Monte Carlo, black-day and 3-week paper forward test, with unchanged thresholds.

Run locally (needs market data): `python -m autotrader ml-generate --budget-minutes 10`.
Don't hand-edit a generated file's params: tuning after seeing results would leak the holdout.

## Dashboard
```bash
pip install -r requirements.txt
git pull                         # get the latest results from the Actions
python -m autotrader serve       # open http://localhost:8000/dashboard/
```
Shows each strategy's stage, test results (equity vs SPY, Monte Carlo band, black days, regime
performance), forward-test progress, paper P&L, positions, orders, combiner allocation and the research log.

### Live dashboard online (repo stays private)
`.github/workflows/dashboard.yml` builds `dist/site/` (`python -m autotrader site`) and publishes it after
every pipeline / trading / ML run, plus hourly while the market is open (a read-only account refresh,
`python -m autotrader refresh`, which never trades or commits). Open pages re-fetch the data every 5 minutes.
It does nothing until one host's secrets exist:
- Cloudflare: `CLOUDFLARE_API_TOKEN` (Workers Scripts: Edit + Account Settings: Read) + `CLOUDFLARE_ACCOUNT_ID`.
  Published as an assets-only Worker at `https://auto-trader.<subdomain>.workers.dev` (repo variable `PAGES_PROJECT`
  renames it). Put Cloudflare Access (Zero Trust, free) in front to require an email login.
- Netlify: `NETLIFY_AUTH_TOKEN` + `NETLIFY_SITE_ID`.
Set the repo variable `DASHBOARD_URL` to the site's address so alerts link to it.

### AI chat ("Ask the AI") and "Build a strategy"
- **Chat** (bottom of the dashboard, or the Ask AI button): the page picks the strategies a question is about
  (names, rule families, tickers, "best", "approved"...), loads their full results and sends them as context
  to `/api/chat` in `worker/index.js`, which asks Cloudflare **Workers AI** (Llama 3.3 70B, free daily
  allowance; on the Workers Free plan it stops at the limit and never bills). No API key exists anywhere: the
  Worker uses the AI binding. Without the Worker (local `serve`, the snapshot file) or once the day's allowance
  is used, the chat answers from the same data with a built-in summary.
- **Build a strategy** tab: describe it in plain words (Workers AI turns it into rules; a built-in reader is
  the fallback), paste a Pine Script strategy, or fill in the rules. Rules use a small Pine-like language
  (`autotrader/custom.py`; parsed, never eval'd, backward-looking only). "Send to the pipeline" opens a GitHub
  issue titled `[strategy] ...`; `.github/workflows/build_strategy.yml` (owner's issues only) checks it,
  writes `strategies/candidates/user_<name>.py`, runs the tests, commits, starts the pipeline and replies on
  the issue. Same tests and thresholds as every idea. CLI: `python -m autotrader custom-add --file spec.json`.
- Size: dashboard.json lists most rejects as one compact table (`strategy_index`, expanded by app.js), and their
  full results go into grouped files `details/<tested-hour>-<n>.json` (60 strategies each). Files from earlier hours
  don't change between deploys, so only new ones upload, and the count stays far below Cloudflare's 20,000-file limit.
- Also on the page: "Closest to passing" (near-misses by bar size), Compare (2-4 strategies side by side, from any
  strategy window, the near-miss table or the chat), "Try a variation" under chat answers, and a line-strength
  slider on the network map.
- Deploy: `dashboard.yml` runs `wrangler deploy --config worker/wrangler.jsonc`; if that is refused it falls
  back to the old assets-only deploy, so the site always updates.

## Alerts (Discord / Telegram / email)
Pings when a strategy passes the tests, is approved, or fails its forward test; when the paper account
falls 1%+ in a day or crosses a new 5% drawdown step; when a sleeve loses 2%+ in a day; when the kill
switch trips or an order fails; and when any Action run fails. Each alert fires once (`state/alerts.json`).
Secrets: `DISCORD_WEBHOOK_URL`; `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID`; and/or email via `SMTP_USERNAME` +
`SMTP_PASSWORD` (a Gmail app password) + `ALERT_EMAIL_TO` (repo variables `SMTP_HOST`/`SMTP_PORT` for non-Gmail). Any mix works.
No secrets = no alerts. Thresholds live under `alerts:` in `config/settings.yaml`. Test with
Actions → "Send test alert" → Run workflow, or locally `python -m autotrader notify --test`.

## Adding a strategy by hand
Copy `strategies/_template.py` to `strategies/candidates/my_idea.py`, implement `weights()`, push.
