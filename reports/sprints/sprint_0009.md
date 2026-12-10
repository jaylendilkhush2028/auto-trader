# Sprint 9 report

Started 2026-12-09T23:20:04Z UTC. Throughput then: ~5,394 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| trend_following | 1448 | 100 | 0 | 0.0 / -14.1% / 0% |
| tactical_allocation | 1348 | 0 | 0 | - |
| market_illiquidity | 1348 | 0 | 0 | - |
| uncertainty_about_risk (new) | 647 | 400 | 0 | 0.92 / +0.1% / 20% |

Total: 4791 queued, 500 tested, 0 passed every test.

- trend_following: picked for its best ideas came closest to passing (top-25 distance 0.00; best sp3_intraday_momentum_last_42581_5m, Sharpe 1.82).
- tactical_allocation: picked for its best ideas came closest to passing (top-25 distance 0.11; best lap_76cde3aed699_protective_aa, Sharpe 1.02).
- market_illiquidity: picked for least explored (387 tested so far).

New category hour (2026-12-10T00:20:04Z to 2026-12-10T01:20:04Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
48 hourly/minute ideas are still waiting for an Actions run.
