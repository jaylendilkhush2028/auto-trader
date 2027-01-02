# Sprint 23 report

Started 2027-01-01T13:28:49Z UTC. Throughput then: ~759 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| volatility_regime | 300 | 300 | 0 | 1.11 / +1.4% / 20% |
| correlation_regime | 300 | 300 | 0 | 1.07 / +0.8% / 15% |
| calendar_seasonal | 400 | 400 | 0 | 1.02 / +0.5% / 19% |
| carry_trade_unwind (new) | 200 | 200 | 0 | 0.86 / -0.3% / 20% |

Total: 1200 queued, 1200 tested, 0 passed every test.

- volatility_regime: picked for its best ideas came closest to passing (top-25 distance 0.00; best ix374640_stock_bond_corr_regime, Sharpe 1.04).
- correlation_regime: picked for its best ideas came closest to passing (top-25 distance 0.02; best lap_400d3c794415_correlation_regime, Sharpe 1.05).
- calendar_seasonal: picked for least explored (465 tested so far).

New category hour (2027-01-01T14:28:49Z to 2027-01-01T15:28:49Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
4 hourly/minute ideas are still waiting for an Actions run.
