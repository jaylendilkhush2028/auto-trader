# Sprint 20 report

Started 2026-12-11T13:30:40Z UTC. Throughput then: ~1,364 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| volatility_regime | 341 | 0 | 0 | - |
| correlation_regime | 341 | 0 | 0 | - |
| overnight_intraday_tug_of_war | 341 | 0 | 0 | - |
| housing_leads_the_cycle (new) | 200 | 200 | 0 | 1.05 / -1.9% / 12% |

Total: 1223 queued, 200 tested, 0 passed every test.

- volatility_regime: picked for its best ideas came closest to passing (top-25 distance 0.00; best lap_4242be6c2af2_breadth_regime, Sharpe 1.1).
- correlation_regime: picked for its best ideas came closest to passing (top-25 distance 0.02; best lap_400d3c794415_correlation_regime, Sharpe 1.05).
- overnight_intraday_tug_of_war: picked for least explored (20 tested so far).

New category hour (2026-12-11T14:30:40Z to 2026-12-11T15:30:40Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
