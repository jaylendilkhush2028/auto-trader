# Sprint 10 report

Started 2026-12-10T01:02:41Z UTC. Throughput then: ~5,396 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| mean_reversion | 1449 | 100 | 0 | 0.92 / -11.2% / 2% |
| pairs_stat_arb | 1349 | 0 | 0 | - |
| breakouts_orb | 1449 | 100 | 0 | 0.22 / -13.7% / 9% |
| risk_appetite_index (new) | 647 | 600 | 0 | 0.99 / +2.4% / 25% |

Total: 4894 queued, 800 tested, 0 passed every test.

- mean_reversion: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_6069ac9fdf0c_ibs_reversion, Sharpe 1.04).
- pairs_stat_arb: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_ccd4430f7d28_lead_lag, Sharpe 1.06).
- breakouts_orb: picked for least explored (462 tested so far).

New category hour (2026-12-10T02:02:41Z to 2026-12-10T03:02:41Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
20 hourly/minute ideas are still waiting for an Actions run.
