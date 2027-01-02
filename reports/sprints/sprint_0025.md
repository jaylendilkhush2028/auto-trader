# Sprint 25 report

Started 2027-01-02T08:11:09Z UTC. Throughput then: ~5,363 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| mean_reversion | 1440 | 1440 | 0 | 1.11 / +1.2% / 17% |
| pairs_stat_arb | 1340 | 1340 | 0 | 1.11 / +0.7% / 15% |
| market_illiquidity | 1340 | 184 | 0 | 1.12 / -0.7% / 14% |
| market_fragility_absorption (new) | 643 | 400 | 0 | 1.02 / -0.1% / 20% |

Total: 4763 queued, 3364 tested, 0 passed every test.

- mean_reversion: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_6069ac9fdf0c_ibs_reversion, Sharpe 1.04).
- pairs_stat_arb: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_ccd4430f7d28_lead_lag, Sharpe 1.06).
- market_illiquidity: picked for least explored (362 tested so far).

New category hour (2027-01-02T09:11:09Z to 2027-01-02T10:11:09Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
5 hourly/minute ideas are still waiting for an Actions run.
