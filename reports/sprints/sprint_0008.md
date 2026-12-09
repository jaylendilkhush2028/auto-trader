# Sprint 8 report

Started 2026-12-09T21:21:57Z UTC. Throughput then: ~5,945 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| volatility_regime | 1347 | 898 | 0 | 1.01 / +0.8% / 19% |
| correlation_regime | 1347 | 0 | 0 | - |
| dispersion_gated_rotation | 1347 | 0 | 0 | - |
| momentum_turning_points (new) | 646 | 400 | 0 | 0.99 / -4.0% / 12% |

Total: 4687 queued, 1298 tested, 0 passed every test.

- volatility_regime: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_4242be6c2af2_breadth_regime, Sharpe 1.1).
- correlation_regime: picked for its best ideas came closest to passing (top-25 distance 0.02; best lap_400d3c794415_correlation_regime, Sharpe 1.05).
- dispersion_gated_rotation: picked for least explored (161 tested so far).

New category hour (2026-12-09T22:21:57Z to 2026-12-09T23:21:57Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
