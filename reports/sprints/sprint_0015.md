# Sprint 15 report

Started 2026-12-10T11:12:23Z UTC. Throughput then: ~4,734 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| trend_following | 1283 | 100 | 0 | 0.0 / -14.1% / 0% |
| tactical_allocation | 1183 | 0 | 0 | - |
| market_illiquidity | 1183 | 0 | 0 | - |
| inflation_surge_rotation (new) | 568 | 568 | 0 | 1.04 / -2.7% / 14% |

Total: 4217 queued, 668 tested, 0 passed every test.

- trend_following: picked for its best ideas came closest to passing (top-25 distance 0.00; best sp3_intraday_momentum_last_42581_5m, Sharpe 1.82).
- tactical_allocation: picked for its best ideas came closest to passing (top-25 distance 0.11; best lap_76cde3aed699_protective_aa, Sharpe 1.02).
- market_illiquidity: picked for least explored (364 tested so far).

New category hour (2026-12-10T12:12:23Z to 2026-12-10T13:12:23Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
49 hourly/minute ideas are still waiting for an Actions run.
