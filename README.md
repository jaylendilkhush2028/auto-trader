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

## Dashboard
```bash
pip install -r requirements.txt
git pull                         # get the latest results from the Actions
python -m autotrader serve       # open http://localhost:8000/dashboard/
```
Shows each strategy's stage, test results (equity vs SPY, Monte Carlo band, black days, regime
performance), forward-test progress, paper P&L, positions, orders, combiner allocation and the research log.

## Adding a strategy by hand
Copy `strategies/_template.py` to `strategies/candidates/my_idea.py`, implement `weights()`, push.
