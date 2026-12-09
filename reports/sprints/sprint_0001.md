# Sprint 1 report

Started 2026-12-09T05:09:53Z UTC. Throughput then: ~22,036 tests/hour (MacBook tester on).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| mean_reversion | 3100 | 3100 | 0 | 1.06 / +1.0% / 16% |
| pairs_stat_arb | 3000 | 3000 | 0 | 1.09 / +0.4% / 18% |
| statistical_ml | 3000 | 3000 | 0 | 1.06 / -1.1% / 20% |
| correlation_regime (new) | 2352 | 2352 | 0 | 1.0 / +0.2% / 18% |

Total: 11452 queued, 11452 tested, 0 passed every test.

- mean_reversion: picked for its best ideas came closest to passing (top-25 distance 0.00; best g_ibs_qqq_0p2_0p7_5_0, Sharpe 1.06).
- pairs_stat_arb: picked for its best ideas came closest to passing (top-25 distance 0.00; best g_ratio_xli_xlu_50_qqq_shy, Sharpe 1.14).
- statistical_ml: picked for least explored (162 tested so far).

New category hour (2026-12-09T06:09:53Z to 2026-12-09T07:09:53Z): 1160 of 11788 laptop tests = 10% (target 10%).
