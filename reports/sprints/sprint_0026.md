# Sprint 26 report

Started 2027-01-02T13:18:52Z UTC. Throughput then: ~4,608 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| volatility_regime | 1151 | 940 | 0 | 1.04 / +0.9% / 20% |
| correlation_regime | 1151 | 0 | 0 | - |
| breakouts_orb | 1251 | 100 | 0 | 0.43 / -10.5% / 25% |
| high_volume_return_premium (new) | 552 | 400 | 0 | 0.98 / -0.7% / 21% |

Total: 4105 queued, 1440 tested, 0 passed every test.

- volatility_regime: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_4242be6c2af2_breadth_regime, Sharpe 1.1).
- correlation_regime: picked for its best ideas came closest to passing (top-25 distance 0.02; best lap_400d3c794415_correlation_regime, Sharpe 1.05).
- breakouts_orb: picked for least explored (462 tested so far).

New category hour (2027-01-02T14:18:52Z to 2027-01-02T15:18:52Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
24 hourly/minute ideas are still waiting for an Actions run.
