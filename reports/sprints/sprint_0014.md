# Sprint 14 report

Started 2026-12-10T09:25:36Z UTC. Throughput then: ~4,050 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| volatility_regime | 1012 | 0 | 0 | - |
| correlation_regime | 1012 | 0 | 0 | - |
| dispersion_gated_rotation | 1012 | 0 | 0 | - |
| global_dollar_cycle (new) | 486 | 400 | 0 | 1.05 / +2.0% / 22% |

Total: 3522 queued, 400 tested, 0 passed every test.

- volatility_regime: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_4242be6c2af2_breadth_regime, Sharpe 1.1).
- correlation_regime: picked for its best ideas came closest to passing (top-25 distance 0.02; best lap_400d3c794415_correlation_regime, Sharpe 1.05).
- dispersion_gated_rotation: picked for least explored (161 tested so far).

New category hour (2026-12-10T10:25:36Z to 2026-12-10T11:25:36Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
