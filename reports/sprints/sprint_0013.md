# Sprint 13 report

Started 2026-12-10T07:09:07Z UTC. Throughput then: ~4,722 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| mean_reversion | 1280 | 100 | 0 | 0.34 / -10.1% / 25% |
| pairs_stat_arb | 1180 | 0 | 0 | - |
| breakouts_orb | 1280 | 100 | 0 | 0.35 / -11.0% / 26% |
| dow_theory_confirmation (new) | 566 | 566 | 0 | 1.03 / -3.0% / 12% |

Total: 4306 queued, 766 tested, 0 passed every test.

- mean_reversion: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_6069ac9fdf0c_ibs_reversion, Sharpe 1.04).
- pairs_stat_arb: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_ccd4430f7d28_lead_lag, Sharpe 1.06).
- breakouts_orb: picked for least explored (462 tested so far).

New category hour (2026-12-10T08:09:07Z to 2026-12-10T09:09:07Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
23 hourly/minute ideas are still waiting for an Actions run.
