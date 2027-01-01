# Sprint 22 report

Started 2026-12-13T13:29:21Z UTC. Throughput then: ~2,125 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| mean_reversion | 631 | 631 | 0 | 1.12 / +3.3% / 19% |
| pairs_stat_arb | 531 | 531 | 0 | 1.1 / +1.3% / 18% |
| market_illiquidity | 531 | 531 | 0 | 1.04 / -0.8% / 16% |
| defensive_leadership (new) | 255 | 255 | 0 | 1.06 / -2.6% / 22% |

Total: 1948 queued, 1948 tested, 0 passed every test.

- mean_reversion: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_6069ac9fdf0c_ibs_reversion, Sharpe 1.04).
- pairs_stat_arb: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_ccd4430f7d28_lead_lag, Sharpe 1.06).
- market_illiquidity: picked for least explored (365 tested so far).

New category hour (2026-12-13T14:29:21Z to 2026-12-13T15:29:21Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
2 hourly/minute ideas are still waiting for an Actions run.
