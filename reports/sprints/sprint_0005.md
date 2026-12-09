# Sprint 5 report

Started 2026-12-09T15:00:49Z UTC. Throughput then: ~4,144 tests/hour (MacBook tester on).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| volatility_regime | 532 | 532 | 0 | 1.06 / +0.3% / 20% |
| correlation_regime | 532 | 532 | 0 | 1.14 / +4.1% / 18% |
| dispersion_gated_rotation | 532 | 532 | 0 | 0.99 / -0.9% / 20% |
| market_illiquidity (new) | 255 | 255 | 0 | 1.06 / +2.2% / 19% |

Total: 1851 queued, 1851 tested, 0 passed every test.

- volatility_regime: picked for its best ideas came closest to passing (top-25 distance 0.00; best sp2_stock_bond_corr_regime_33110, Sharpe 1.12).
- correlation_regime: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_400d3c794415_correlation_regime, Sharpe 1.05).
- dispersion_gated_rotation: picked for least explored (80 tested so far).

New category hour (2026-12-09T16:00:49Z to 2026-12-09T17:00:49Z): 55 of 10098 laptop tests = 0% (target 10%).
