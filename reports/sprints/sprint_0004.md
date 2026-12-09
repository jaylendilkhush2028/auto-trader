# Sprint 4 report

Started 2026-12-09T12:40:12Z UTC. Throughput then: ~671 tests/hour (MacBook tester OFF).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| mean_reversion | 400 | 277 | 0 | 1.12 / +4.2% / 18% |
| pairs_stat_arb | 300 | 0 | 0 | - |
| chart_patterns | 400 | 100 | 0 | 0.39 / -12.4% / 16% |
| dispersion_gated_rotation (new) | 200 | 80 | 0 | 0.86 / -5.2% / 21% |

Total: 1300 queued, 457 tested, 0 passed every test.

- mean_reversion: picked for its best ideas came closest to passing (top-25 distance 0.00; best sp1_ibs_reversion_18491, Sharpe 1.32).
- pairs_stat_arb: picked for its best ideas came closest to passing (top-25 distance 0.00; best c5_ov_kelly_g_lead_hyg_40_qqq_ief, Sharpe 1.32).
- chart_patterns: picked for least explored (539 tested so far).

New category hour (2026-12-09T13:40:12Z to 2026-12-09T14:40:12Z): 43 of 790 laptop tests = 5% (target 10%).
3 hourly/minute ideas are still waiting for an Actions run.
