# Sprint 21 report

Started 2026-12-12T13:24:03Z UTC. Throughput then: ~3,470 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| tactical_allocation | 867 | 0 | 0 | - |
| trend_following | 967 | 100 | 0 | 0.0 / -13.8% / 0% |
| dispersion_gated_rotation | 867 | 0 | 0 | - |
| precious_metals_fear_gauge (new) | 416 | 400 | 0 | 1.07 / -2.5% / 13% |

Total: 3117 queued, 500 tested, 0 passed every test.

- tactical_allocation: picked for its best ideas came closest to passing (top-25 distance 0.11; best lap_76cde3aed699_protective_aa, Sharpe 1.02).
- trend_following: picked for its best ideas came closest to passing (top-25 distance 0.13; best lap_14c3876e14d3_sma_switch, Sharpe 1.08).
- dispersion_gated_rotation: picked for least explored (161 tested so far).

New category hour (2026-12-12T14:24:03Z to 2026-12-12T15:24:03Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
4 hourly/minute ideas are still waiting for an Actions run.
