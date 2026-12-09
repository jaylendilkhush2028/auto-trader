# Sprint 7 report

Started 2026-12-09T18:41:13Z UTC. Throughput then: ~8,362 tests/hour (MacBook tester on).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| mean_reversion | 1523 | 100 | 0 | 0.51 / -11.0% / 21% |
| pairs_stat_arb | 1423 | 0 | 0 | - |
| volume_return_dynamics | 1423 | 0 | 0 | - |
| volatility_asymmetry (new) | 683 | 0 | 0 | - |

Total: 5052 queued, 100 tested, 0 passed every test.

- mean_reversion: picked for its best ideas came closest to passing (top-25 distance 0.00; best sp4_ibs_reversion_43738, Sharpe 1.44).
- pairs_stat_arb: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_ccd4430f7d28_lead_lag, Sharpe 1.06).
- volume_return_dynamics: picked for least explored (400 tested so far).

New category hour (2026-12-09T19:41:13Z to 2026-12-09T20:41:13Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
1 hourly/minute ideas are still waiting for an Actions run.
