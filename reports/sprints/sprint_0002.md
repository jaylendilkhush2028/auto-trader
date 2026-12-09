# Sprint 2 report

Started 2026-12-09T08:59:15Z UTC. Throughput then: ~7,458 tests/hour (MacBook tester on).

| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |
|---|---|---|---|---|
| volatility_regime | 1698 | 571 | 0 | 1.05 / +0.8% / 20% |
| correlation_regime | 1698 | 0 | 0 | - |
| price_action_smc | 1798 | 100 | 0 | 0.55 / -9.7% / 18% |
| psychological_anchors (new) | 815 | 0 | 0 | - |

Total: 6009 queued, 671 tested, 0 passed every test.

- volatility_regime: picked for its best ideas came closest to passing (top-25 distance 0.00; best evo9910_evo9801_evo9564_g_sbcorr_xlk_tlt_21_100, Sharpe 1.16).
- correlation_regime: picked for its best ideas came closest to passing (top-25 distance 0.07; best sp1_correlation_regime_29180, Sharpe 1.16).
- price_action_smc: picked for least explored (410 tested so far).

New category hour (2026-12-09T09:59:15Z to 2026-12-09T10:59:15Z): 0 of 0 laptop tests = n/a (no laptop tests in that hour yet) (target 10%).
7 hourly/minute ideas are still waiting for an Actions run.
