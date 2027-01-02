# Sprint 24 report

Started 2027-01-02T04:44:28Z UTC. Throughput then: ~5,358 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| tactical_allocation | 1339 | 1339 | 0 | 1.05 / +0.6% / 18% |
| trend_following | 1439 | 1439 | 0 | 0.99 / -0.1% / 20% |
| dispersion_gated_rotation | 1339 | 432 | 0 | 1.03 / -1.3% / 18% |
| financial_turbulence (new) | 643 | 400 | 0 | 1.0 / -0.1% / 19% |

Total: 4760 queued, 3610 tested, 0 passed every test.

- tactical_allocation: picked for its best ideas came closest to passing (top-25 distance 0.11; best lap_76cde3aed699_protective_aa, Sharpe 1.02).
- trend_following: picked for its best ideas came closest to passing (top-25 distance 0.13; best lap_14c3876e14d3_sma_switch, Sharpe 1.08).
- dispersion_gated_rotation: picked for least explored (161 tested so far).

New category hour (2027-01-02T05:44:28Z to 2027-01-02T06:44:28Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
63 hourly/minute ideas are still waiting for an Actions run.
