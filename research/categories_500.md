# Jaylen's 500 categories (2026-12-09): what tests each one

Categories 1-50 are in `categories_50.md`. This file covers 51-500. Every testable category is a mechanical rule
run through the same pipeline and the same pass rules as everything else (beat SPY buy-and-hold, Sharpe, max
drawdown 20%, 100+ trades, Monte Carlo, black-day, real costs). Backlog entries: `research/backlog_seed_500.py`
(`category_list: "jaylen_500"`, names `c5_*` daily, `gi_*` intraday).

Rule modules: `indicator_rules.py` (I), `pattern_rules.py` (P), `flow_rules.py` (F), `stat_rules.py` (S),
`intraday_rules_extra.py` (X), older rules in `families.py` / `price_action.py` / `intraday_rules.py` (old).
Every daily rule is also an intraday rule as `pa_<name>` (except the slow model rules).

## Exact definitions used for the fuzzy ones
- Swing points: a high/low counts only once k bars on each side have closed (no repainting).
- Chart patterns: built from the last 3-6 confirmed swings, with a tolerance in ATRs for "equal" levels;
  entry on a close through the neckline / breakout line, stop at the pattern's far side, target = pattern height,
  signal expires after `expiry` bars.
- Harmonics: XABCD ratio windows from Carney (e.g. Gartley AB=0.618 XA, D=0.786 XA), buy in the PRZ on a close
  back up, stop beyond X.
- Fibonacci: retracement buy at 0.5-0.618 of the last swing in an uptrend; OTE = 0.62-0.79; Elliott "wave 3" =
  a 0.382-0.786 pullback after an impulse that broke the prior high.
- VSA / Wyckoff: volume and spread ranked against a 20-50 day window; spring = undercut of a trading-range low
  that closes back inside on above-average volume, etc. (docstrings in `flow_rules.py`).
- ICT zones: inversion FVG = a gap price closed through; BPR = overlap of opposite gaps; "mid" entry = consequent
  encroachment / mean threshold.

## Map
| # | Category | Rule |
|---|---|---|
| 51-53 | Fibonacci retracement / extension, Elliott wave | P `fib_rule` retrace / extension / elliott |
| 54-60 | Harmonic, Gartley, Bat, Butterfly, Crab, Cypher, AB=CD | P `harmonic` |
| 61-71, 74-76, 79-80 | H&S, inverse H&S, double/triple tops & bottoms, wedges, triangles, cup & handle, rectangle, diamond, broadening | P `chart_pattern` (17 patterns) |
| 72-73 | Flag, pennant | P `flag_pattern` |
| 77-78 | Rounding bottom / top | P `rounding` |
| 81, 144-145 | Keltner channel / breakout / mean reversion | old `keltner_breakout`, I `keltner_reversion` |
| 82, 146-147, 193 | Donchian channel / breakout / turtle | old `donchian` |
| 83, 148-150 | ATR, trailing stop, breakout, volatility filter | I `atr_rule`, overlays `chandelier`, `atr_filter` |
| 84, 480 | Parabolic SAR / stop-and-reverse | I `parabolic_sar` (side both = SAR) |
| 85-100, 121-137 | CCI, Williams %R, momentum, ROC, TSI, DMI, Aroon, CMF, MFI, OBV, A/D, volume osc., EOM, Force, TRIX; all RSI/MACD/stochastic variants (level, centerline, signal, histogram, divergence, hidden divergence, double/slow/fast stochastic) | I `osc_rule` (22 indicators x level/zero/signal/divergence/hidden_divergence) |
| 99 | Elder ray | I `elder_ray` |
| 101-120 | Triple MA, Hull, WMA, adaptive, KAMA, ribbon, envelope, pullback, bounce, reversal, golden/death cross, 9/20/50/100/200 EMA & SMA, MTF EMA, slope | I `ma_rule` (8 MA kinds x 10 modes) |
| 122 | RSI trendline break | old `trendline` on price; RSI trendlines not added (same signal as RSI divergence + trendline) |
| 123, 125 | RSI failure swing, range shift | I `rsi_failure_swing`, `rsi_range_shift` |
| 138-143 | Bollinger walk, mean reversion, breakout, width, %B, re-entry | I `bollinger_rule`, old `bollinger_breakout`, `pctb_reversion`, `bb_squeeze` |
| 151-160 | VWAP reversion/bounce/breakout/deviation/bands/cross, rolling/weekly/monthly/anchored VWAP | old `vwap_trend`, X `vwap_bands` (intraday) |
| 161, 183-187 | Session / previous day, week, month high-low, daily/weekly/monthly range breakout | P `bar_breakout`, X `pdhl`, `hod_breakout` |
| 162-171, 179-180 | Asian/London sessions, kill zones, overlaps, overnight range, pre-market, after-hours | **Not testable**: our bars are regular US hours only (09:30-16:00 ET); US ETFs barely trade in those sessions. NY open/close parts are covered by `orb`, `opening_drive`, `momentum_last` |
| 172, 284 | Initial balance | X `ib_breakout` break / fade |
| 173-174 | Opening drive / reversal | X `opening_drive`, `judas_swing` |
| 175-178 | Opening gap, gap and go, gap fill, gap reversal | X `gap_and_go`, old `gap_fade` |
| 188-192, 194-200 | Inside/outside day, NR4/NR7, three-bar, turtle soup, failed/false breakout, VCP, range expansion, compression | P `bar_breakout`, old `nr7_breakout`, `breakout_retest` |
| 201-205, 208-210, 222-224, 229 | SMC, MSS, BOS, CHoCH, FVG, OB, breaker, mitigation, Silver Bullet, Unicorn, Judas, daily bias | already in 1-50 (`market_structure`, `fvg_retrace`, `order_block`, `structure_block`, X session rules; `bias="daily"` intraday filter) |
| 206-207, 211-212, 242-244 | IFVG, BPR, rejection & propulsion blocks, consequent encroachment, mean threshold | F `ict_zone` |
| 213, 239-241, 245 | Liquidity void, displacement & retracement, opening gap imbalance | old `displacement`, `fvg_retrace`, `gap_and_go` |
| 214-218, 233-238 | Liquidity pools, buy/sell-side, internal/external range, equal highs/lows, inducement, raid, run | F `liquidity_pool` sweep / run |
| 219 | OTE | P `fib_rule` ote |
| 220, 225-227, 249-250 | Market maker model, ICT 2022/23/24 models | F `ict_2022` (2023/2024 are refinements of the same sweep-MSS-FVG sequence; not separate rules) |
| 221 | Power of Three | X `power_of_three` |
| 228 | Weekly profile | F `weekly_profile` |
| 230-232, 492 | SMT / intermarket divergence, intermarket analysis | F `smt_divergence`, old `lead_lag`, `ratio_regime` |
| 246-248 | Institutional footprint / accumulation / distribution | F `wyckoff`, `vsa_signal` (no institutional order data exists for us) |
| 251-270 | VSA, Wyckoff (accumulation, distribution, spring, upthrust, SOS, SOW, LPS, LPSY, effort vs result), climaxes, no demand/supply, stopping volume, absorption, exhaustion, volume confirmation/divergence | F `vsa_signal`, `wyckoff`, old `breakout_volume` |
| 271-280 | Delta, CVD, bid-ask imbalance, footprint, cluster, order flow, DOM, Level 2, time & sales, tape | **Not testable**: needs trade-by-trade aggressor data or the order book; we have OHLCV bars |
| 281-300 | Market/volume profile, POC, VAH/VAL, single prints, poor highs, naked POC, LVN/HVN, rejection/acceptance, fixed/visible/session/composite profile, developing POC/value area, auction theory | F `volume_profile`, X `value_area`, `dev_poc` (profiles built from bar volume, not tick volume) |
| 301-303 | Cointegration pairs, correlation breakdown, statistical mean reversion | old `pairs_ols`, `pairs_reversion`, `stat_arb_residual`, `zscore_reversion`, S `kalman_pairs` |
| 304 | Ornstein-Uhlenbeck | S `ou_reversion` |
| 305 | Kalman filter | S `kalman_trend`, `kalman_pairs` |
| 306 | Hidden Markov model | S `hmm_regime` |
| 307 | Bayesian | S `bayes_updown` |
| 308 | Monte Carlo | Used as a validation test on every strategy, not a signal |
| 309 | Markov chain | S `markov_chain` |
| 310-324, 340 | Regression, polynomial, ridge, lasso, elastic net, logistic, LDA, QDA, random forest, gradient boosting (XGBoost/LightGBM/CatBoost all map to sklearn's GBM), SVM, KNN, ensemble | S `wf_model` (walk-forward refits every 126 days, trained only on the past) |
| 325-330 | Neural networks, deep learning, RNN, LSTM, GRU, transformer | S `wf_model` mlp + the existing ML generator (`autotrader/ml/`). Deep sequence nets are **not added**: no GPU in Actions, and on ~2,500 daily bars they overfit; the MLP stands in |
| 331-334 | Reinforcement learning, Q-learning, DQN, policy gradient | S `q_learning` (tabular). DQN / policy gradient not added for the same compute reason |
| 335-336 | Genetic / evolutionary algorithms | `autotrader/evolve.py` already breeds rejected ideas each run |
| 337-339 | PSO, Bayesian / hyperparameter optimization | **Not added as strategies**: they are parameter searches; searching settings to fit history is what the luck (deflated Sharpe) check warns about. Autogen's small parameter steps already explore settings, and each counts as a trial |
| 341-348 | Sentiment, social media, news, earnings sentiment, text mining, NLP, event-driven, news surprise | **Not testable**: no historical news/social archive with timestamps back to 2010 in our data sources |
| 349, 365-369 | Earnings gap, earnings momentum, PEAD, insider, analyst revisions, short interest | **Not testable**: single-stock events; we trade ETFs and have no fundamentals/filings feed |
| 350-356 | Economic calendar, rate decisions, CPI, PPI, NFP, FOMC, central bank | old `macro_announcement` (NFP + FOMC dates), `fomc_cycle`. CPI/PPI release dates aren't in our calendar yet, so those two aren't tested separately |
| 357-360 | Treasury yields, yield curve, bond spread, credit spread | old `ratio_regime` with TLT/SHY, IEF/SHY, HYG/LQD, HYG/IEF, LQD/IEF ratios |
| 361-364 | Dividend capture, merger/acquisition arbitrage, spin-offs | **Not testable**: single-stock corporate events (deal terms, ex-dates per stock) |
| 370-376, 380-400 | Options flow, GEX, gamma squeeze, delta hedging, gamma scalping, theta, vega, skew, every options spread, covered call, CSP, protective put, collar, box, conversion | **Not testable**: Alpaca paper here trades stocks/ETFs; no historical options chains. Covered-call and put-write exposure can be held via ETFs (e.g. QYLD, PUTW) but those are fund holdings, not our strategy |
| 377-379 | Implied vol, historical vol, volatility risk premium | F `vrp_switch` (VIX vs realized), old `vix_term_structure`, `vol_regime` |
| 401-403, 411-412 | Stat arb, index arbitrage, ETF arbitrage, cross-market/asset arbitrage | stat arb = old `stat_arb_residual`. True index/ETF arbitrage (NAV vs price, creation/redemption) is **not testable**: needs intraday NAV and authorized-participant access |
| 404-410, 413-424 | Futures, spot-futures, cash-and-carry, calendar, triangular, cross-exchange, latency, funding rate, perpetual basis, futures curve, contango/backwardation, calendar spreads, crack/crush/spark spreads | **Not testable** as written (futures/crypto/FX). Closest ETF versions are queued: contango/backwardation via `vix_term_structure`; inter/intra-commodity spreads as ETF pairs (GLD/SLV, XLE/USO, XOP/USO, XME/GDX) |
| 425-450 | Dark pools, order-book imbalance, queue position, all market-making, tick/spread/news scalping, microstructure, trade intensity, price impact, VWAP/TWAP/IS execution, iceberg detection | **Not testable**: needs sub-second data, the order book, or is an execution method rather than a signal. 9 EMA scalping (435-437) runs on 1m/5m bars as `pa_ma_rule` |
| 451-455 | Trend channel, regression channel breakout, regression mean reversion, std-dev channel, Donchian mean reversion | old `regression_channel`, `regression_trend`, `channel_position`, `donchian` |
| 456-461 | Adaptive trend, dual/relative/absolute/cross-sectional/time-series momentum | old `efficiency_trend`, `trend_ensemble`, `relative_strength_switch`, `tsmom`, `xs_momentum` (+ many variants) |
| 462-465 | Risk parity, vol targeting, minimum variance, max Sharpe | old `risk_parity_trend`, `min_variance_trend`, overlay `vol_target` (max-Sharpe weights are too unstable out of sample; min variance stands in) |
| 466-472, 476-477 | Kelly, fractional Kelly, vol/ATR sizing, fixed fractional/ratio, pyramiding, scale-in/out | overlays `kelly` (half Kelly, capped at 1), `atr_size`, `vol_target`, `scale_in`, `scale_out` |
| 473, 475 | Anti-martingale / reverse martingale | overlay `scale_in` (adds to winners) |
| 474 | Martingale | **Refused**: doubling down after losses has unbounded risk; it can't pass the drawdown rule honestly. `grid_ladder` is the bounded version |
| 478-489 | Trailing stop, chandelier, time exit, R:R targets, multiple TPs, break-even, dynamic/volatility/support/resistance/structure stops | overlays `chandelier`, `time_exit`, `breakeven`, `scale_out`; R:R and structure stops are built into the price-action rules (`_sim` stops at swing levels) |
| 490-491 | Multi-timeframe confluence, top-down | I `ma_rule` mtf, intraday `bias="daily"` filter |
| 493-494 | Sector / relative strength rotation | old `xs_momentum` on sectors, `relative_strength_switch` |
| 495-499 | Seasonal, day-of-week, month-of-year, overnight drift, weekend effect | old `seasonal_switch`, `same_month_seasonality`, `day_of_week`, `turnaround_tuesday`, X `overnight_hold` |
| 500 | Adaptive multi-strategy | the regime combiner for approved strategies + random / network blends |

## Connecting strategies
New rules join the blends automatically: `autogen.random_blends` mixes 2-4 SPY-beating daily ideas and
`network.py` pairs low-correlation tested ideas, from any family. The exit/sizing overlays are also queued on the
20 best tested ideas (`c5_ov_*`, priority 1).
