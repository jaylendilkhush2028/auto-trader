# Sprint 11 report

Started 2026-12-10T03:07:31Z UTC. Throughput then: ~5,395 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| volatility_regime | 1348 | 0 | 0 | - |
| correlation_regime | 1348 | 0 | 0 | - |
| dispersion_gated_rotation | 1348 | 0 | 0 | - |
| overnight_intraday_tug_of_war (new) | 647 | 600 | 0 | 1.07 / -2.3% / 13% |

Total: 4691 queued, 600 tested, 0 passed every test.

- volatility_regime: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_4242be6c2af2_breadth_regime, Sharpe 1.1).
- correlation_regime: picked for its best ideas came closest to passing (top-25 distance 0.02; best lap_400d3c794415_correlation_regime, Sharpe 1.05).
- dispersion_gated_rotation: picked for least explored (161 tested so far).

New category hour (2026-12-10T04:07:31Z to 2026-12-10T05:07:31Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
