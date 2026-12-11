# Sprint 19 report

Started 2026-12-10T18:56:08Z UTC. Throughput then: ~4,082 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| mean_reversion | 1120 | 100 | 0 | 0.27 / -12.1% / 16% |
| pairs_stat_arb | 1020 | 0 | 0 | - |
| breakouts_orb | 1120 | 100 | 0 | 0.66 / -7.2% / 14% |
| momentum_panic_states (new) | 489 | 0 | 0 | - |

Total: 3749 queued, 200 tested, 0 passed every test.

- mean_reversion: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_6069ac9fdf0c_ibs_reversion, Sharpe 1.04).
- pairs_stat_arb: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_ccd4430f7d28_lead_lag, Sharpe 1.06).
- breakouts_orb: picked for least explored (462 tested so far).

New category hour (2026-12-10T19:56:08Z to 2026-12-10T20:56:08Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
30 hourly/minute ideas are still waiting for an Actions run.
