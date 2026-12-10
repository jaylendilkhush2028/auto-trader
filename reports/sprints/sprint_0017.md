# Sprint 17 report

Started 2026-12-10T15:21:00Z UTC. Throughput then: ~5,431 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| volatility_regime | 1357 | 0 | 0 | - |
| correlation_regime | 1357 | 0 | 0 | - |
| dispersion_gated_rotation | 1357 | 0 | 0 | - |
| oil_shock_underreaction (new) | 651 | 600 | 0 | 1.01 / -2.3% / 12% |

Total: 4722 queued, 600 tested, 0 passed every test.

- volatility_regime: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_4242be6c2af2_breadth_regime, Sharpe 1.1).
- correlation_regime: picked for its best ideas came closest to passing (top-25 distance 0.02; best lap_400d3c794415_correlation_regime, Sharpe 1.05).
- dispersion_gated_rotation: picked for least explored (161 tested so far).

New category hour (2026-12-10T16:21:00Z to 2026-12-10T17:21:00Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
