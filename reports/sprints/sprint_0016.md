# Sprint 16 report

Started 2026-12-10T13:13:46Z UTC. Throughput then: ~5,421 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| mean_reversion | 1455 | 100 | 0 | 0.52 / -10.3% / 14% |
| pairs_stat_arb | 1355 | 0 | 0 | - |
| breakouts_orb | 1455 | 100 | 0 | 0.31 / -11.6% / 17% |
| monetary_policy_stance (new) | 650 | 400 | 0 | 1.13 / -2.0% / 13% |

Total: 4915 queued, 600 tested, 0 passed every test.

- mean_reversion: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_6069ac9fdf0c_ibs_reversion, Sharpe 1.04).
- pairs_stat_arb: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_ccd4430f7d28_lead_lag, Sharpe 1.06).
- breakouts_orb: picked for least explored (462 tested so far).

New category hour (2026-12-10T14:13:46Z to 2026-12-10T15:13:46Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
18 hourly/minute ideas are still waiting for an Actions run.
