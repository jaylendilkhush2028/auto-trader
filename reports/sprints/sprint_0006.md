# Sprint 6 report

Started 2026-12-09T17:08:15Z UTC. Throughput then: ~14,545 tests/hour (MacBook tester on).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| trend_following | 2565 | 0 | 0 | - |
| tactical_allocation | 2465 | 1535 | 0 | 1.12 / +2.4% / 18% |
| market_illiquidity | 2465 | 2465 | 0 | 1.06 / +0.5% / 19% |
| volume_return_dynamics (new) | 1183 | 400 | 0 | 1.02 / -2.4% / 18% |

Total: 8678 queued, 4400 tested, 0 passed every test.

- trend_following: picked for its best ideas came closest to passing (top-25 distance 0.00; best sp3_intraday_momentum_last_42581_5m, Sharpe 1.82).
- tactical_allocation: picked for its best ideas came closest to passing (top-25 distance 0.11; best lap_76cde3aed699_protective_aa, Sharpe 1.02).
- market_illiquidity: picked for least explored (369 tested so far).

New category hour (2026-12-09T18:08:15Z to 2026-12-09T19:08:15Z): 400 of 4236 laptop tests = 9% (target 10%).
100 hourly/minute ideas are still waiting for an Actions run.
