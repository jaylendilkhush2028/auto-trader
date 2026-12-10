# Sprint 12 report

Started 2026-12-10T05:19:05Z UTC. Throughput then: ~5,395 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| trend_following | 1448 | 100 | 0 | 0.0 / -14.1% / 0% |
| tactical_allocation | 1348 | 0 | 0 | - |
| market_illiquidity | 1348 | 0 | 0 | - |
| macro_momentum (new) | 647 | 200 | 0 | 1.01 / -2.6% / 19% |

Total: 4791 queued, 300 tested, 0 passed every test.

- trend_following: picked for its best ideas came closest to passing (top-25 distance 0.00; best sp3_intraday_momentum_last_42581_5m, Sharpe 1.82).
- tactical_allocation: picked for its best ideas came closest to passing (top-25 distance 0.11; best lap_76cde3aed699_protective_aa, Sharpe 1.02).
- market_illiquidity: picked for least explored (367 tested so far).

New category hour (2026-12-10T06:19:05Z to 2026-12-10T07:19:05Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
36 hourly/minute ideas are still waiting for an Actions run.
