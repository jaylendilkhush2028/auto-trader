# Sprint 18 report

Started 2026-12-10T17:39:42Z UTC. Throughput then: ~4,763 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| trend_following | 1290 | 100 | 0 | 0.16 / -13.0% / 23% |
| tactical_allocation | 1190 | 0 | 0 | - |
| market_illiquidity | 1190 | 0 | 0 | - |
| flight_to_safety_episodes (new) | 571 | 0 | 0 | - |

Total: 4241 queued, 100 tested, 0 passed every test.

- trend_following: picked for its best ideas came closest to passing (top-25 distance 0.00; best sp3_intraday_momentum_last_42581_5m, Sharpe 1.82).
- tactical_allocation: picked for its best ideas came closest to passing (top-25 distance 0.11; best lap_76cde3aed699_protective_aa, Sharpe 1.02).
- market_illiquidity: picked for least explored (364 tested so far).

New category hour (2026-12-10T18:39:42Z to 2026-12-10T19:39:42Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
41 hourly/minute ideas are still waiting for an Actions run.
