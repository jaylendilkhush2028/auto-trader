# Jaylen's 50 strategy categories: how each one is tested

Added 2026-12-09. Each category was looked up (papers where they exist, the originator's own rules where they
don't) and turned into a mechanical rule the pipeline can test with the same gates as everything else: beat SPY
buy-and-hold over the backtest, Sharpe ≥ 1, max drawdown ≤ 20%, ≥ 100 trades, Monte Carlo, black-day test,
real costs (intraday: half spread + slippage + fees per fill, 2x-cost stress).

Code: `autotrader/price_action.py` (daily families, also run on intraday bars as `pa_<name>`),
`autotrader/intraday_rules_extra.py` (session rules), sources in `autotrader/price_action_sources.py`.
Backlog entries: `research/backlog_seed_categories.py` (field `category_list: "jaylen_50"`, 739 ideas:
435 daily, 218 minute-bar, 86 hourly).

## Shared definitions (so chart ideas become exact)
- **Swing high/low**: bar p's high beats the k bars before it and is not beaten by the k bars after it. It is only
  known k bars later and is used from then on (no repainting).
- **ATR**: 14-bar average true range of past bars. Zones and "strong" moves are measured in ATRs.
- **Fair value gap**: three candles where candle 3's low is above candle 1's high (bullish), zone = that gap.
- **Stops/targets** are checked on closes; the engine fills at the next bar, so no rule gets an intrabar fill it
  couldn't have had. Intraday rules start each day flat and are out at the close.

## The 50 categories

| # | Category | Rule(s) | Exact definition (short) |
|---|---|---|---|
| 1 | Support & resistance | `sr_bounce` | Rejection bar at the n-bar low (close up, back above it); stop below; target the n-bar high (Osler, FRBNY 2000) |
| 2 | Breakout | `breakout_volume` (+ existing `donchian`, `bollinger_breakout`, `keltner_breakout`, `nr7_breakout`) | Close > n-bar high on 1.5x volume, chandelier ATR stop |
| 3 | Retest | `breakout_retest` | After a break, first pullback to within 0.5 ATR of the level that closes above it |
| 4 | Trendline | `trendline` | Line through the last two swing highs (break) or lows (bounce) |
| 5 | Supply & demand | `demand_zone` | Quiet base bar + strong move bar = zone; first return into a fresh zone |
| 6 | Market structure (BOS/CHoCH) | `market_structure` | Close above last swing high: BOS if structure up, CHoCH if it was down; exit below last swing low |
| 7 | Fair value gap | `fvg_retrace` | First retrace into a fresh gap, stop below it, 2R |
| 8 | Order block | `order_block` | Last down candle before a strong bar that breaks the n-bar high; buy the return |
| 9 | Liquidity sweep | `liquidity_sweep` | Trade below the n-bar low, close back above it |
| 10 | Candlesticks | `candle_pattern` | Engulfing, hammer/pin bar, inside-bar break, morning star (Nison); tested on DJIA by Marshall et al. 2006: no value |
| 11 | MACD crossover | `macd_cross` (+ existing `macd_trend`) | MACD vs signal line, optional zero-line filter |
| 12 | RSI divergence | `rsi_divergence` | Lower swing low with higher RSI low, RSI < 40; exit RSI > 60 |
| 13 | EMA crossover | `ema_cross` (+ existing `sma_cross`) | 12/26, 20/50, 50/200 |
| 14 | 200 EMA trend | `ema_trend` (+ existing `sma_trend`) | Above the 200 EMA, optionally rising |
| 15 | Bollinger reversal | existing `lower_band_touch`, `pctb_reversion` | Already tested; variants keep coming from evolution/autogen |
| 16 | VWAP | `vwap_bands` (+ existing `vwap_trend`) | Revert from 2-sd VWAP bands, or ride closes beyond them |
| 17 | Stochastic | existing `stochastic_reversion` | Already tested |
| 18 | ADX | `adx_trend` | ADX > 25 and +DI > -DI |
| 19 | Ichimoku | `ichimoku` | Above the (displaced) cloud, tenkan > kijun, lagging span confirms |
| 20 | Supertrend | `supertrend` | ATR(10) x 3 ratcheting band |
| 21 | ICT Silver Bullet | `silver_bullet` (1m/5m) | First FVG between 10:00 and 11:00 after a sweep of the 9:30-10:00 range (or yesterday's low/high), stop behind the gap, 2R, out by the close. Pre-market ranges aren't in regular-hours data, so the opening range stands in |
| 22 | ICT Unicorn | `structure_block` kind=breaker + `require_fvg`; `order_block` + `require_fvg` | Trade only where the breaker (or order block) overlaps an FVG from the same move |
| 23 | Judas swing | `judas_swing` | First 30-60 min push from the open reverses through the open: trade the reversal |
| 24 | Power of Three (AMD) | `power_of_three` | Opening range, push beyond it, close back inside: trade to the other side |
| 25 | Liquidity grab reversal | `liquidity_sweep` confirm=True; `pdhl` mode=sweep | Sweep + bullish close in the top half of the bar; or sweep of yesterday's high/low |
| 26 | Breaker block | `structure_block` kind=breaker | Swing low swept the prior low, then a break of the swing high: last up candle before the sweep is the zone |
| 27 | Mitigation block | `structure_block` kind=mitigation | Swing low held above the prior low (failed), then a break: last down candle before it is the zone |
| 28 | Displacement | `displacement` | Bar range > 1.5 ATR with a body > 70%: trade its direction for a few bars |
| 29 | Premium & discount | `premium_discount` | In an uptrend buy below 30% of the n-bar range, sell above 70% |
| 30 | Previous day high/low | `pdhl` | Breakout of yesterday's high/low, or sweep and reclaim |
| 31 | Mean reversion | existing (`rsi_reversion`, `ibs_reversion`, `zscore_reversion`, ...) | Already the most-tested group |
| 32 | Statistical arbitrage | `stat_arb_residual` | Avellaneda-Lee s-score of each sector/industry ETF's residual vs SPY, beta-hedged |
| 33 | Pairs trading | `pairs_ols` (+ existing `pairs_reversion`) | Rolling-hedge-ratio spread z-score |
| 34 | Z-score | existing `zscore_reversion` | Already tested |
| 35 | Linear regression channel | `regression_channel` | Buy a close below the lower 2-sd channel of a rising line, exit at the line |
| 36 | Bollinger squeeze | `bb_squeeze` | Band width in its lowest 20%, then a close outside the band |
| 37 | Market Profile | `value_area` kind=tpo | Yesterday's 70% value area from time at price; Dalton's 80% rule or open-outside acceptance |
| 38 | Volume Profile | `value_area` kind=volume | Same, with volume at price |
| 39 | Volatility breakout | `vol_breakout` | Larry Williams: open ± k x yesterday's range |
| 40 | Correlation trading | existing `stock_bond_corr_regime`, `lead_lag`, `ratio_regime`, `cross_asset_tsmom` | Already tested (stock_bond_corr_regime is among the best) |
| 41 | HFT | **not testable here** | Needs co-location, microsecond latency and direct exchange access; Alpaca routes orders through market makers (no direct access) and caps the trading API at 200 requests/min; our finest data is 1-minute bars |
| 42 | Market making | **not testable here** | Needs the full order book, queue position, maker rebates and sub-second quoting; a retail account posting quotes every minute would be picked off. A bar backtest can't model fills honestly |
| 43 | Grid trading | `grid_ladder` | Long-only bounded grid around the n-bar average |
| 44 | DCA | **not a signal** | DCA is a deposit schedule, not a trading rule. With a fixed $100k it just phases into SPY, so it trails buy-and-hold whenever the market rises (Vanguard 2012: lump sum beat DCA about 2/3 of the time) and can't pass the beat-SPY rule by construction |
| 45 | Momentum | existing (`xs_momentum`, `tsmom`, `xs_13612w`, ...) | Already the second-biggest group |
| 46 | Pairs mean reversion | `pairs_ols`, `pairs_reversion` | Same as 33 |
| 47 | Machine learning | existing ML generator (`ml_*`) | Already running |
| 48 | News-based | `macro_announcement` | Hold only over employment-report and FOMC days (Savor & Wilson 2013). Real-time headline trading needs a paid news feed and can't be backtested from bars |
| 49 | Opening range breakout | existing `orb` | Already tested across 1m-1h, many settings |
| 50 | Trend following | existing (`sma_trend`, `donchian`, `trend_ensemble`, ...) | Already the biggest group |

## Leverage
Most of these rules are in the market a small fraction of the time, so they can have good Sharpe but almost never
out-earn SPY buy-and-hold. Selected rules also run on TQQQ/UPRO (allowed: `max_etf_leverage: 3`), which is the only
honest way a low-exposure rule can beat SPY; the 20% drawdown gate still applies.
