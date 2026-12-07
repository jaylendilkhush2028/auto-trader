# Strategy backlog (500 ideas)

Generated from `research/backlog.jsonl` on 2026-12-07; that file is the live queue with each idea's status and result.
66 published rules, each tested on the markets where its source says it should work, with the source's own settings (no tuning).

| Rule | Ideas | Source |
|---|---|---|
| `xs_momentum` | 14 | [Moskowitz & Grinblatt, 'Do Industries Explain Momentum?' (J. Finance 1999); Faber (2010)](https://doi.org/10.1111/0022-1082.00146) |
| `xs_13612w` | 14 | [Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624) |
| `relative_strength_switch` | 14 | [Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum](https://www.optimalmomentum.com/) |
| `ratio_regime` | 14 | [Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation](https://doi.org/10.1257/aer.102.4.1692) |
| `month_end_rebalance_flow` | 14 | [Harvey, Mazzoleni & Melone, 'The Unintended Consequences of Rebalancing' (NBER 2025)](https://www.nber.org/papers/w33554) |
| `lead_lag` | 14 | [Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007)](https://doi.org/10.1016/j.jfineco.2005.09.010) |
| `pairs_reversion` | 14 | [Gatev, Goetzmann & Rouwenhorst, 'Pairs Trading' (RFS 2006)](https://doi.org/10.1093/rfs/hhj020) |
| `ibs_reversion` | 13 | [Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014)](https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf) |
| `vigilant_aa` | 12 | [Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624) |
| `breadth_regime` | 12 | [Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624) |
| `sma_trend` | 11 | [Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461) |
| `donchian` | 11 | [Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules](https://doi.org/10.1016/j.jbankfin.2009.08.004) |
| `generalized_momentum` | 11 | [Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735) |
| `trend_and_vol` | 10 | [Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing](https://www.nber.org/papers/w22208) |
| `vol_regime` | 10 | [Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018)](https://www.nber.org/papers/w22208) |
| `xs_riskadj_momentum` | 9 | [Barroso & Santa-Clara, 'Momentum has its moments' (JFE 2015); risk-adjusted ranking](https://doi.org/10.1016/j.jfineco.2014.11.010) |
| `xs_low_vol` | 9 | [Baker, Bradley & Wurgler, 'Benchmarks as Limits to Arbitrage: the low-volatility anomaly' (FAJ 2011)](https://doi.org/10.2469/faj.v67.n1.4) |
| `xs_52w_high` | 9 | [George & Hwang, 'The 52-Week High and Momentum Investing' (J. Finance 2004)](https://doi.org/10.1111/j.1540-6261.2004.00695.x) |
| `xs_frog_in_pan` | 9 | [Da, Gurun & Warachka, 'Frog in the Pan: Continuous Information and Momentum' (RFS 2014)](https://doi.org/10.1093/rfs/hhu003) |
| `xs_momentum_acceleration` | 9 | Gettleman & Marks, 'Acceleration Strategies' (2006); Chen & Yu momentum acceleration |
| `xs_residual_momentum` | 8 | [Blitz, Huij & Martens, 'Residual Momentum' (J. Empirical Finance 2011)](https://doi.org/10.1016/j.jempfin.2011.01.003) |
| `xs_momentum_trend_gate` | 8 | [Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016): avoid momentum in bear markets](https://doi.org/10.1016/j.jfineco.2015.12.002) |
| `xs_reversal` | 8 | [Lehmann, 'Fads, Martingales, and Market Efficiency' (QJE 1990): weekly reversal](https://doi.org/10.2307/2937816) |
| `xs_long_term_reversal` | 8 | [De Bondt & Thaler (1985); Balvers, Wu & Gilliland, country mean reversion (J. Finance 2000)](https://doi.org/10.1111/0022-1082.00228) |
| `same_month_seasonality` | 8 | [Heston & Sadka, 'Seasonality in the cross-section of stock returns' (JFE 2008); Quantpedia sector seasonality](https://quantpedia.com/front-running-seasonality-in-us-stock-sectors/) |
| `sma_cross` | 7 | [Brock, Lakonishok & LeBaron, 'Simple Technical Trading Rules' (J. Finance 1992)](https://doi.org/10.1111/j.1540-6261.1992.tb04681.x) |
| `sma_band` | 7 | [Brock, Lakonishok & LeBaron (1992) band filter; Faber (2007)](https://doi.org/10.1111/j.1540-6261.1992.tb04681.x) |
| `tsmom` | 7 | [Moskowitz, Ooi & Pedersen, 'Time Series Momentum' (JFE 2012)](https://doi.org/10.1016/j.jfineco.2011.11.003) |
| `trend_ensemble` | 7 | [Hurst, Ooi & Pedersen, 'A Century of Evidence on Trend-Following Investing' (2017)](https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing) |
| `bollinger_breakout` | 7 | Bollinger, 'Bollinger on Bollinger Bands' (2001); Lento & Gradojevic (2007) |
| `keltner_breakout` | 7 | Keltner (1960) channels as revised by Raschke; Kaufman, 'Trading Systems and Methods' |
| `macd_trend` | 7 | [Chong & Ng, 'Technical analysis and the London stock exchange: MACD and RSI rules' (AEL 2008)](https://doi.org/10.1080/13504850600993598) |
| `regression_trend` | 7 | Clenow, 'Stocks on the Move' (2015): regression-slope x R-squared momentum |
| `rsi_reversion` | 6 | Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008) |
| `cumulative_rsi` | 6 | Connors & Alvarez, 'High Probability ETF Trading' (2009): cumulative RSI |
| `ibs_rsi_combo` | 6 | [Pagonidis (NAAIM 2014) IBS combined with Connors RSI(2)](https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf) |
| `pctb_reversion` | 6 | Connors & Alvarez, 'High Probability ETF Trading' (2009): %b strategy |
| `double_seven` | 6 | Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008): Double 7s |
| `three_day_lows` | 6 | Connors & Alvarez, 'High Probability ETF Trading' (2009): 3-day high/low method |
| `down_streak` | 6 | [Lo & MacKinlay (RFS 1990) short-horizon reversal; Connors consecutive-down-days rule](https://doi.org/10.1093/rfs/3.2.175) |
| `zscore_reversion` | 6 | [Lo & MacKinlay, 'When are contrarian profits due to stock market overreaction?' (RFS 1990)](https://doi.org/10.1093/rfs/3.2.175) |
| `williams_r` | 6 | Williams, %R oscillator (1973); Connors & Alvarez (2008) |
| `stochastic_reversion` | 6 | Lane stochastic oscillator; Kaufman, 'Trading Systems and Methods' |
| `pullback_in_trend` | 6 | Connors & Alvarez (2008): buy pullbacks above the 200-day |
| `lower_band_touch` | 6 | Bollinger (2001): close below the lower band |
| `capitulation` | 6 | [Campbell, Grossman & Wang, 'Trading Volume and Serial Correlation in Stock Returns' (QJE 1993)](https://doi.org/10.2307/2118454) |
| `vol_spike_reversion` | 6 | [Nagel, 'Evaporating Liquidity' (RFS 2012): reversal pays most when volatility spikes](https://doi.org/10.1093/rfs/hhs066) |
| `gap_down_reversion` | 6 | [Caporale & Plastun, 'Price gaps: another market anomaly?' (2017)](https://doi.org/10.1080/10293523.2017.1333563) |
| `nr7_breakout` | 6 | Crabel, 'Day Trading with Short Term Price Patterns' (1990): NR7 inside day |
| `weekly_low_reversion` | 6 | Connors & Alvarez (2009): close below the prior week's low |
| `turnaround_tuesday` | 6 | [Abraham & Ikenberry, 'The Individual Investor and the Weekend Effect' (JFQA 1994)](https://doi.org/10.2307/2331130) |
| `efficiency_trend` | 6 | Kaufman, 'Trading Systems and Methods': efficiency ratio |
| `drawdown_control` | 6 | [Grossman & Zhou, 'Optimal investment strategies for controlling drawdowns' (Math. Finance 1993)](https://doi.org/10.1111/j.1467-9965.1993.tb00044.x) |
| `channel_position` | 6 | Clenow, 'Following the Trend' (2013): channel position as exposure |
| `protective_aa` | 5 | [Keller & Keuning, 'Protective Asset Allocation' (SSRN 2016)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734) |
| `canary_aa` | 5 | [Keller & Keuning, DAA (SSRN 2018) and Keller, 'Relative and Absolute Momentum in Times of Rising/Low Yields: BAA' (SSRN 2022)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4166845) |
| `risk_parity_trend` | 5 | [Clare, Seaton, Smith & Thomas, 'The trend is our friend: risk parity, momentum and trend following' (JBEF 2016)](https://doi.org/10.1016/j.jbef.2016.01.002) |
| `turn_of_month` | 5 | [McConnell & Xu, 'Equity Returns at the Turn of the Month' (FAJ 2008)](https://doi.org/10.2469/faj.v64.n2.11) |
| `min_variance_trend` | 4 | [Clarke, de Silva & Thorley, 'Minimum-Variance Portfolios' (JPM 2006); Keller, Elastic Asset Allocation](https://doi.org/10.3905/jpm.2006.661366) |
| `breadth_scaled` | 4 | [Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734) |
| `stock_bond_corr_regime` | 4 | [Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003)](https://doi.org/10.3905/jfi.2003.319353) |
| `fomc_cycle` | 3 | [Cieslak, Morse & Vissing-Jorgensen, 'Stock Returns over the FOMC Cycle' (J. Finance 2019)](https://doi.org/10.1111/jofi.12818) |
| `mid_month_payday` | 3 | [Ogden, 'Turn-of-Month Evaluations of Liquid Profits and Stock Returns' (J. Finance 1990)](https://doi.org/10.1111/j.1540-6261.1990.tb02427.x) |
| `opex_week` | 3 | [Quantpedia, 'Option-Expiration Week Effect' (Stivers & Sun 2013)](https://quantpedia.com/strategies/option-expiration-week-effect) |
| `seasonal_switch` | 3 | [Bouman & Jacobsen, 'The Halloween Indicator' (AER 2002); Jacobsen & Visaltanachoti (2009)](https://doi.org/10.1257/000282802762024683) |
| `day_of_week` | 1 | [French, 'Stock Returns and the Weekend Effect' (JFE 1980)](https://doi.org/10.1016/0304-405X(80)90021-5) |

## All ideas in test order

1. **rsi2_idx_vt**: Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
2. **cumrsi_idx_vt**: Buy when 2-day cumulative RSI(2) < 35 above the 200-day, sell on RSI(2) > 65 (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
3. **ibs_rsi_idx_vt**: Buy when IBS < 0.25 AND RSI(2) < 25 above the 200-day; exit on IBS > 0.75 or RSI > 70 (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
4. **pctb_idx_vt**: Buy after 3 closes with Bollinger %b < 0.2 above the 200-day, sell at %b > 0.8 (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
5. **double7_idx_vt**: Buy a 7-day closing low above the 200-day, sell at a 7-day closing high (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
6. **3day_lows_idx_vt**: Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
7. **down3_idx_vt**: Buy after 3 straight down closes above the 200-day, sell on the first up close (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
8. **zscore_idx_vt**: Buy when price is 1.5 std below its 10-day mean (above the 200-day), sell at the mean (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
9. **willr_idx_vt**: Buy when Williams %R(10) < -90 above the 200-day, sell above -30 (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
10. **stoch_idx_vt**: Buy when Stochastic %K(14) < 10 above the 200-day, sell above 60 (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
11. **pullback5_idx_vt**: Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
12. **lowerbb_idx_vt**: Buy a close below the lower 20-day Bollinger band, sell at the middle band (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
13. **capit_idx_vt**: Buy a 2-sigma down day on 1.5x normal volume, hold 5 days (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
14. **volspike_idx_vt**: Buy when 5-day volatility is in its top 10% for the year and price is under its 10-day average; sell above it (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
15. **gapdown_idx_vt**: Buy a gap down below yesterday's low that closes red, above the 200-day; sell above yesterday's high (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
16. **nr7_idx_vt**: Buy an NR7 inside day above the 200-day, sell on a close above the prior high (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
17. **weeklow_idx_vt**: Buy a close below last week's low above the 200-day, sell above the prior day's high (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
18. **turn_tue_idx_vt**: Buy a down Monday close above the 200-day, sell Tuesday's close (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
19. **ibs_trend_idx_vt**: IBS < 0.2 entry only above the 200-day; exit IBS > 0.8 or 5 days (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
20. **sma200_multi**: Hold each ETF while it closes above its 200-day average on a 10-ETF multi-asset set.
21. **golden_cross_multi**: Hold while the 50-day average is above the 200-day on a 10-ETF multi-asset set.
22. **sma_band_multi**: Hold above the 200-day with a 2% band to cut whipsaws on a 10-ETF multi-asset set.
23. **tsmom12_multi**: Hold each ETF whose 12-month return (skip last month) is positive, monthly on a 10-ETF multi-asset set.
24. **trend_ens_multi**: Exposure = share of 1/3/6/12-month returns that are positive, weekly on a 10-ETF multi-asset set.
25. **donchian55_multi**: Turtle breakout: buy a 55-day high, sell a 20-day low on a 10-ETF multi-asset set.
26. **bb_breakout_multi**: Buy a close above the upper 20-day band, sell at the middle band on a 10-ETF multi-asset set.
27. **keltner_multi**: Buy a close above EMA(20)+2 ATR, sell below the EMA on a 10-ETF multi-asset set.
28. **macd_multi**: Hold while MACD(12,26) is above its signal line and above zero on a 10-ETF multi-asset set.
29. **regslope_multi**: Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 on a 10-ETF multi-asset set.
30. **effratio_multi**: Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative on a 10-ETF multi-asset set.
31. **ddcontrol_multi**: Hold, but step out after a 10% drawdown from the 1-year high until price retakes the 50-day on a 10-ETF multi-asset set.
32. **channel_pos_multi**: Exposure = position inside the 6-month high-low channel when in the upper half, weekly on a 10-ETF multi-asset set.
33. **mom12_1_sectors**: Hold the top 3 by 12-month return skipping the last month, monthly on the 9 SPDR sectors.
34. **sharpe_mom_sectors**: Hold the top 3 by 6-month return / volatility if positive, monthly on the 9 SPDR sectors.
35. **mom13612w_sectors**: Hold the top 3 by Keller's 13612W momentum if positive, monthly on the 9 SPDR sectors.
36. **lowvol_sectors**: Hold the 3 least volatile (63-day) ETFs, monthly on the 9 SPDR sectors.
37. **near_high_sectors**: Hold the 3 ETFs closest to their 52-week high, monthly on the 9 SPDR sectors.
38. **frog_sectors**: Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on the 9 SPDR sectors.
39. **resid_mom_sectors**: Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly on the 9 SPDR sectors.
40. **mom_accel_sectors**: Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on the 9 SPDR sectors.
41. **mom_gate_sectors**: Top 3 by 6-month return only while SPY is above its 200-day; else cash on the 9 SPDR sectors.
42. **faa_sectors**: Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive on the 9 SPDR sectors.
43. **week_rev_sectors**: Buy the 2 worst performers of the past week, rebalance weekly on the 9 SPDR sectors.
44. **lt_rev_sectors**: Buy the 3 worst 3-year performers (skip last year), monthly on the 9 SPDR sectors.
45. **seasonal_xs_sectors**: Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years on the 9 SPDR sectors.
46. **paa_multi**: Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on a 10-ETF multi-asset set.
47. **canary_multi**: Keller DAA/BAA: hold the top 4 by 13612W momentum; each canary (EEM, IEF) with negative momentum moves half the book to the best of SHY/IEF/LQD on a 10-ETF multi-asset set.
48. **rp_trend_multi**: Inverse-volatility weights across assets above their 200-day; downtrending share goes to cash on a 10-ETF multi-asset set.
49. **vaa_g4_b1k1**: Keller VAA: hold the top 1 risky asset(s) by 13612W momentum only if fewer than 1 risky asset(s) are negative, else the best defensive bond ETF on .
50. **rs_abs_spy_tlt**: Hold the stronger of SPY/TLT over 63 days only if its return is positive, else SHY on .
51. **ratio_hyg_ief_50_spy_mt**: Risk-on when credit (HYG/IEF) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
52. **trendvol_spy_ief**: Hold SPY when SPY is above its 200-day and volatility is calm (or price is near a 20-day high), else IEF on .
53. **rebal_flow_spy_tlt_5d**: Pension rebalancing flows: over the last 5 sessions of each month hold whichever of SPY/TLT is behind month-to-date on .
54. **minvar_trend_multi**: Long-only minimum-variance (shrunk covariance) across assets above their 200-day, monthly on a 10-ETF multi-asset set.
55. **lead_xlf_20**: Hold SPY when financials rose over the last 20 days, else SHY on .
56. **volreg_spy_ief**: Hold SPY when SPY's 20-day volatility is below its 1-year median, else IEF on .
57. **breadth_sectors_200_50**: Hold SPY when more than 50% of sectors are above their 200-day average, else IEF on .
58. **breadth_scaled_sectors**: SPY weight = share of sectors above their 200-day (in quarter steps), the rest in IEF on .
59. **sbcorr_spy_tlt**: 60/40 SPY/TLT while their 63-day correlation is negative; otherwise half in each only if above its 200-day on .
60. **tom_idx**: Hold over the last trading day and first 3 days of each month on SPY/QQQ/IWM/DIA.
61. **fomc_even_spy**: Hold only in even weeks (0, 2, 4, 6) of the FOMC meeting cycle on SPY.
62. **pair_xly_xlp**: Pairs trade XLY/XLP: when the 20-day z-score of their price ratio passes 2, long the cheap leg and short the rich one until it reverts on .
63. **payday_spy**: Hold around the 15th (semi-monthly payroll inflows) on SPY.
64. **opex_spy**: Hold only during monthly options-expiration week on SPY.
65. **season_cyc_def**: Hold XLY/XLI/XLB/XLK in months [11, 12, 1, 2, 3, 4], otherwise XLP/XLU/XLV on .
66. **dow_fri_spy**: Hold SPY only on fri sessions on SPY.
67. **rsi2_idx_cv**: Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
68. **cumrsi_idx_cv**: Buy when 2-day cumulative RSI(2) < 35 above the 200-day, sell on RSI(2) > 65 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
69. **ibs_rsi_idx_cv**: Buy when IBS < 0.25 AND RSI(2) < 25 above the 200-day; exit on IBS > 0.75 or RSI > 70 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
70. **pctb_idx_cv**: Buy after 3 closes with Bollinger %b < 0.2 above the 200-day, sell at %b > 0.8 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
71. **double7_idx_cv**: Buy a 7-day closing low above the 200-day, sell at a 7-day closing high (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
72. **3day_lows_idx_cv**: Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
73. **down3_idx_cv**: Buy after 3 straight down closes above the 200-day, sell on the first up close (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
74. **zscore_idx_cv**: Buy when price is 1.5 std below its 10-day mean (above the 200-day), sell at the mean (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
75. **willr_idx_cv**: Buy when Williams %R(10) < -90 above the 200-day, sell above -30 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
76. **stoch_idx_cv**: Buy when Stochastic %K(14) < 10 above the 200-day, sell above 60 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
77. **pullback5_idx_cv**: Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
78. **lowerbb_idx_cv**: Buy a close below the lower 20-day Bollinger band, sell at the middle band (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
79. **capit_idx_cv**: Buy a 2-sigma down day on 1.5x normal volume, hold 5 days (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
80. **volspike_idx_cv**: Buy when 5-day volatility is in its top 10% for the year and price is under its 10-day average; sell above it (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
81. **gapdown_idx_cv**: Buy a gap down below yesterday's low that closes red, above the 200-day; sell above yesterday's high (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
82. **nr7_idx_cv**: Buy an NR7 inside day above the 200-day, sell on a close above the prior high (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
83. **weeklow_idx_cv**: Buy a close below last week's low above the 200-day, sell above the prior day's high (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
84. **turn_tue_idx_cv**: Buy a down Monday close above the 200-day, sell Tuesday's close (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
85. **ibs_trend_idx_cv**: IBS < 0.2 entry only above the 200-day; exit IBS > 0.8 or 5 days (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
86. **sma200_multi_vt**: Hold each ETF while it closes above its 200-day average (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
87. **golden_cross_multi_vt**: Hold while the 50-day average is above the 200-day (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
88. **sma_band_multi_vt**: Hold above the 200-day with a 2% band to cut whipsaws (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
89. **tsmom12_multi_vt**: Hold each ETF whose 12-month return (skip last month) is positive, monthly (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
90. **trend_ens_multi_vt**: Exposure = share of 1/3/6/12-month returns that are positive, weekly (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
91. **donchian55_multi_vt**: Turtle breakout: buy a 55-day high, sell a 20-day low (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
92. **bb_breakout_multi_vt**: Buy a close above the upper 20-day band, sell at the middle band (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
93. **keltner_multi_vt**: Buy a close above EMA(20)+2 ATR, sell below the EMA (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
94. **macd_multi_vt**: Hold while MACD(12,26) is above its signal line and above zero (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
95. **regslope_multi_vt**: Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
96. **effratio_multi_vt**: Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
97. **ddcontrol_multi_vt**: Hold, but step out after a 10% drawdown from the 1-year high until price retakes the 50-day (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
98. **channel_pos_multi_vt**: Exposure = position inside the 6-month high-low channel when in the upper half, weekly (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
99. **mom12_1_countries**: Hold the top 3 by 12-month return skipping the last month, monthly on 18 country ETFs.
100. **sharpe_mom_countries**: Hold the top 3 by 6-month return / volatility if positive, monthly on 18 country ETFs.
101. **mom13612w_countries**: Hold the top 3 by Keller's 13612W momentum if positive, monthly on 18 country ETFs.
102. **lowvol_countries**: Hold the 3 least volatile (63-day) ETFs, monthly on 18 country ETFs.
103. **near_high_countries**: Hold the 3 ETFs closest to their 52-week high, monthly on 18 country ETFs.
104. **frog_countries**: Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on 18 country ETFs.
105. **resid_mom_countries**: Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly on 18 country ETFs.
106. **mom_accel_countries**: Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on 18 country ETFs.
107. **mom_gate_countries**: Top 3 by 6-month return only while SPY is above its 200-day; else cash on 18 country ETFs.
108. **faa_countries**: Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive on 18 country ETFs.
109. **week_rev_countries**: Buy the 2 worst performers of the past week, rebalance weekly on 18 country ETFs.
110. **lt_rev_countries**: Buy the 3 worst 3-year performers (skip last year), monthly on 18 country ETFs.
111. **seasonal_xs_countries**: Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years on 18 country ETFs.
112. **paa_global_eq**: Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on 6 global equity ETFs.
113. **canary_global_eq**: Keller DAA/BAA: hold the top 4 by 13612W momentum; each canary (EEM, IEF) with negative momentum moves half the book to the best of SHY/IEF/LQD on 6 global equity ETFs.
114. **rp_trend_global_eq**: Inverse-volatility weights across assets above their 200-day; downtrending share goes to cash on 6 global equity ETFs.
115. **vaa_g4_b1k2**: Keller VAA: hold the top 2 risky asset(s) by 13612W momentum only if fewer than 1 risky asset(s) are negative, else the best defensive bond ETF on .
116. **rs_abs_spy_efa**: Hold the stronger of SPY/EFA over 63 days only if its return is positive, else SHY on .
117. **ratio_xly_xlp_50_spy_mt**: Risk-on when cyclical/defensive (XLY/XLP) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
118. **trendvol_spy_shy**: Hold SPY when SPY is above its 200-day and volatility is calm (or price is near a 20-day high), else SHY on .
119. **rebal_flow_spy_ief_5d**: Pension rebalancing flows: over the last 5 sessions of each month hold whichever of SPY/IEF is behind month-to-date on .
120. **sma10m_multi**: Faber timing: hold each ETF above its 10-month (210-day) average, checked monthly on a 10-ETF multi-asset set.
121. **donchian20_multi**: Short Turtle breakout: buy a 20-day high, sell a 10-day low on a 10-ETF multi-asset set.
122. **mom12_1_multi**: Hold the top 3 by 12-month return skipping the last month, monthly on a 10-ETF multi-asset set.
123. **sharpe_mom_multi**: Hold the top 3 by 6-month return / volatility if positive, monthly on a 10-ETF multi-asset set.
124. **mom13612w_multi**: Hold the top 3 by Keller's 13612W momentum if positive, monthly on a 10-ETF multi-asset set.
125. **lowvol_multi**: Hold the 3 least volatile (63-day) ETFs, monthly on a 10-ETF multi-asset set.
126. **near_high_multi**: Hold the 3 ETFs closest to their 52-week high, monthly on a 10-ETF multi-asset set.
127. **frog_multi**: Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on a 10-ETF multi-asset set.
128. **resid_mom_multi**: Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly on a 10-ETF multi-asset set.
129. **mom_accel_multi**: Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on a 10-ETF multi-asset set.
130. **mom_gate_multi**: Top 3 by 6-month return only while SPY is above its 200-day; else cash on a 10-ETF multi-asset set.
131. **faa_multi**: Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive on a 10-ETF multi-asset set.
132. **week_rev_multi**: Buy the 2 worst performers of the past week, rebalance weekly on a 10-ETF multi-asset set.
133. **lt_rev_multi**: Buy the 3 worst 3-year performers (skip last year), monthly on a 10-ETF multi-asset set.
134. **seasonal_xs_multi**: Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years on a 10-ETF multi-asset set.
135. **vaa_g4_b2k1**: Keller VAA: hold the top 1 risky asset(s) by 13612W momentum only if fewer than 2 risky asset(s) are negative, else the best defensive bond ETF on .
136. **rs_abs_qqq_iwm**: Hold the stronger of QQQ/IWM over 63 days only if its return is positive, else SHY on .
137. **ratio_iwm_spy_50_spy_mt**: Risk-on when small/large (IWM/SPY) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
138. **trendvol_qqq_ief**: Hold QQQ when QQQ is above its 200-day and volatility is calm (or price is near a 20-day high), else IEF on .
139. **sma10m_multi_vt**: Faber timing: hold each ETF above its 10-month (210-day) average, checked monthly (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
140. **donchian20_multi_vt**: Short Turtle breakout: buy a 20-day high, sell a 10-day low (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
141. **mom3_sectors**: Hold the top 3 by 3-month return, monthly on the 9 SPDR sectors.
142. **mom13612w_safe_multi**: Top 3 by 13612W momentum; slots with negative momentum go to IEF/SHY on a 10-ETF multi-asset set.
143. **vaa_g4_b2k2**: Keller VAA: hold the top 2 risky asset(s) by 13612W momentum only if fewer than 2 risky asset(s) are negative, else the best defensive bond ETF on .
144. **rs_abs_spy_gld**: Hold the stronger of SPY/GLD over 63 days only if its return is positive, else SHY on .
145. **ratio_dbc_ief_50_spy_mt**: Risk-on when inflation (DBC/IEF) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
146. **trendvol_iwm_ief**: Hold IWM when IWM is above its 200-day and volatility is calm (or price is near a 20-day high), else IEF on .
147. **mom3_countries**: Hold the top 3 by 3-month return, monthly on 18 country ETFs.
148. **mom13612w_safe_global_eq**: Top 3 by 13612W momentum; slots with negative momentum go to IEF/SHY on 6 global equity ETFs.
149. **rs_abs_eem_efa**: Hold the stronger of EEM/EFA over 63 days only if its return is positive, else SHY on .
150. **ratio_tip_ief_50_spy_mt**: Risk-on when breakeven inflation (TIP/IEF) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
151. **trendvol_efa_ief**: Hold EFA when EFA is above its 200-day and volatility is calm (or price is near a 20-day high), else IEF on .
152. **mom3_multi**: Hold the top 3 by 3-month return, monthly on a 10-ETF multi-asset set.
153. **rs_abs_xly_xlp**: Hold the stronger of XLY/XLP over 63 days only if its return is positive, else SHY on .
154. **ratio_spy_tlt_50_spy_mt**: Risk-on when stocks/bonds (SPY/TLT) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
155. **trendvol_eem_ief**: Hold EEM when EEM is above its 200-day and volatility is calm (or price is near a 20-day high), else IEF on .
156. **mom6_abs_sectors**: Hold the top 3 by 6-month return if positive, monthly on the 9 SPDR sectors.
157. **rs_abs_spy_ief**: Hold the stronger of SPY/IEF over 63 days only if its return is positive, else SHY on .
158. **ratio_xli_xlu_50_spy_mt**: Risk-on when industrials/utilities (XLI/XLU) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
159. **trendvol_spy_tlt_gld**: Hold SPY/QQQ when SPY is above its 200-day and volatility is calm (or price is near a 20-day high), else TLT/GLD on .
160. **mom6_abs_countries**: Hold the top 3 by 6-month return if positive, monthly on 18 country ETFs.
161. **rs_abs_tlt_gld**: Hold the stronger of TLT/GLD over 63 days only if its return is positive, else SHY on .
162. **ratio_eem_spy_50_spy_mt**: Risk-on when EM/US (EEM/SPY) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
163. **trendvol_tlt_shy**: Hold TLT when TLT is above its 200-day and volatility is calm (or price is near a 20-day high), else SHY on .
164. **mom6_abs_multi**: Hold the top 3 by 6-month return if positive, monthly on a 10-ETF multi-asset set.
165. **rs_abs_iwd_iwf**: Hold the stronger of IWD/IWF over 63 days only if its return is positive, else SHY on .
166. **ratio_slv_gld_50_spy_mt**: Risk-on when silver/gold is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
167. **trendvol_gld_shy**: Hold GLD when GLD is above its 200-day and volatility is calm (or price is near a 20-day high), else SHY on .
168. **rs_abs_hyg_ief**: Hold the stronger of HYG/IEF over 63 days only if its return is positive, else SHY on .
169. **ratio_xlf_xlu_50_spy_mt**: Risk-on when financials/utilities (XLF/XLU) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
170. **trendvol_vnq_ief**: Hold VNQ when VNQ is above its 200-day and volatility is calm (or price is near a 20-day high), else IEF on .
171. **rs_abs_qqq_tlt**: Hold the stronger of QQQ/TLT over 63 days only if its return is positive, else SHY on .
172. **ratio_kre_spy_50_spy_mt**: Risk-on when regional banks/SPY is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
173. **rs_abs_iwm_spy**: Hold the stronger of IWM/SPY over 63 days only if its return is positive, else SHY on .
174. **ratio_hyg_lqd_50_spy_mt**: Risk-on when junk/IG (HYG/LQD) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
175. **ratio_xhb_spy_50_spy_mt**: Risk-on when homebuilders/SPY is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
176. **ratio_smh_spy_50_spy_mt**: Risk-on when semis/SPY is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
177. **rsi2_idx**: Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 on SPY/QQQ/IWM/DIA.
178. **cumrsi_idx**: Buy when 2-day cumulative RSI(2) < 35 above the 200-day, sell on RSI(2) > 65 on SPY/QQQ/IWM/DIA.
179. **ibs_rsi_idx**: Buy when IBS < 0.25 AND RSI(2) < 25 above the 200-day; exit on IBS > 0.75 or RSI > 70 on SPY/QQQ/IWM/DIA.
180. **pctb_idx**: Buy after 3 closes with Bollinger %b < 0.2 above the 200-day, sell at %b > 0.8 on SPY/QQQ/IWM/DIA.
181. **double7_idx**: Buy a 7-day closing low above the 200-day, sell at a 7-day closing high on SPY/QQQ/IWM/DIA.
182. **3day_lows_idx**: Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day on SPY/QQQ/IWM/DIA.
183. **down3_idx**: Buy after 3 straight down closes above the 200-day, sell on the first up close on SPY/QQQ/IWM/DIA.
184. **zscore_idx**: Buy when price is 1.5 std below its 10-day mean (above the 200-day), sell at the mean on SPY/QQQ/IWM/DIA.
185. **willr_idx**: Buy when Williams %R(10) < -90 above the 200-day, sell above -30 on SPY/QQQ/IWM/DIA.
186. **stoch_idx**: Buy when Stochastic %K(14) < 10 above the 200-day, sell above 60 on SPY/QQQ/IWM/DIA.
187. **pullback5_idx**: Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high on SPY/QQQ/IWM/DIA.
188. **lowerbb_idx**: Buy a close below the lower 20-day Bollinger band, sell at the middle band on SPY/QQQ/IWM/DIA.
189. **capit_idx**: Buy a 2-sigma down day on 1.5x normal volume, hold 5 days on SPY/QQQ/IWM/DIA.
190. **volspike_idx**: Buy when 5-day volatility is in its top 10% for the year and price is under its 10-day average; sell above it on SPY/QQQ/IWM/DIA.
191. **gapdown_idx**: Buy a gap down below yesterday's low that closes red, above the 200-day; sell above yesterday's high on SPY/QQQ/IWM/DIA.
192. **nr7_idx**: Buy an NR7 inside day above the 200-day, sell on a close above the prior high on SPY/QQQ/IWM/DIA.
193. **weeklow_idx**: Buy a close below last week's low above the 200-day, sell above the prior day's high on SPY/QQQ/IWM/DIA.
194. **turn_tue_idx**: Buy a down Monday close above the 200-day, sell Tuesday's close on SPY/QQQ/IWM/DIA.
195. **ibs_trend_idx**: IBS < 0.2 entry only above the 200-day; exit IBS > 0.8 or 5 days on SPY/QQQ/IWM/DIA.
196. **sma200_faber5**: Hold each ETF while it closes above its 200-day average on Faber's 5 asset classes.
197. **golden_cross_faber5**: Hold while the 50-day average is above the 200-day on Faber's 5 asset classes.
198. **sma_band_faber5**: Hold above the 200-day with a 2% band to cut whipsaws on Faber's 5 asset classes.
199. **tsmom12_faber5**: Hold each ETF whose 12-month return (skip last month) is positive, monthly on Faber's 5 asset classes.
200. **trend_ens_faber5**: Exposure = share of 1/3/6/12-month returns that are positive, weekly on Faber's 5 asset classes.
201. **donchian55_faber5**: Turtle breakout: buy a 55-day high, sell a 20-day low on Faber's 5 asset classes.
202. **bb_breakout_faber5**: Buy a close above the upper 20-day band, sell at the middle band on Faber's 5 asset classes.
203. **keltner_faber5**: Buy a close above EMA(20)+2 ATR, sell below the EMA on Faber's 5 asset classes.
204. **macd_faber5**: Hold while MACD(12,26) is above its signal line and above zero on Faber's 5 asset classes.
205. **regslope_faber5**: Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 on Faber's 5 asset classes.
206. **effratio_faber5**: Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative on Faber's 5 asset classes.
207. **ddcontrol_faber5**: Hold, but step out after a 10% drawdown from the 1-year high until price retakes the 50-day on Faber's 5 asset classes.
208. **channel_pos_faber5**: Exposure = position inside the 6-month high-low channel when in the upper half, weekly on Faber's 5 asset classes.
209. **mom12_1_global_eq**: Hold the top 3 by 12-month return skipping the last month, monthly on 6 global equity ETFs.
210. **sharpe_mom_global_eq**: Hold the top 3 by 6-month return / volatility if positive, monthly on 6 global equity ETFs.
211. **mom13612w_global_eq**: Hold the top 3 by Keller's 13612W momentum if positive, monthly on 6 global equity ETFs.
212. **lowvol_global_eq**: Hold the 3 least volatile (63-day) ETFs, monthly on 6 global equity ETFs.
213. **near_high_global_eq**: Hold the 3 ETFs closest to their 52-week high, monthly on 6 global equity ETFs.
214. **frog_global_eq**: Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on 6 global equity ETFs.
215. **resid_mom_global_eq**: Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly on 6 global equity ETFs.
216. **mom_accel_global_eq**: Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on 6 global equity ETFs.
217. **mom_gate_global_eq**: Top 3 by 6-month return only while SPY is above its 200-day; else cash on 6 global equity ETFs.
218. **faa_global_eq**: Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive on 6 global equity ETFs.
219. **week_rev_global_eq**: Buy the 2 worst performers of the past week, rebalance weekly on 6 global equity ETFs.
220. **lt_rev_global_eq**: Buy the 3 worst 3-year performers (skip last year), monthly on 6 global equity ETFs.
221. **seasonal_xs_global_eq**: Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years on 6 global equity ETFs.
222. **minvar_trend_global_eq**: Long-only minimum-variance (shrunk covariance) across assets above their 200-day, monthly on 6 global equity ETFs.
223. **paa_sectors**: Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on the 9 SPDR sectors.
224. **canary_sectors**: Keller DAA/BAA: hold the top 4 by 13612W momentum; each canary (EEM, IEF) with negative momentum moves half the book to the best of SHY/IEF/LQD on the 9 SPDR sectors.
225. **rp_trend_sectors**: Inverse-volatility weights across assets above their 200-day; downtrending share goes to cash on the 9 SPDR sectors.
226. **vaa_g12_b1k1**: Keller VAA: hold the top 1 risky asset(s) by 13612W momentum only if fewer than 1 risky asset(s) are negative, else the best defensive bond ETF on .
227. **rs_spy_tlt_63**: Hold whichever of SPY or TLT has the higher 63-day return, weekly on .
228. **lead_iwm_20**: Hold SPY when small caps rose over the last 20 days, else SHY on .
229. **volreg_spy_shy**: Hold SPY when SPY's 20-day volatility is below its 1-year median, else SHY on .
230. **breadth_sectors_50_50**: Hold SPY when more than 50% of sectors are above their 50-day average, else IEF on .
231. **breadth_scaled_countries**: SPY weight = share of countries above their 200-day (in quarter steps), the rest in IEF on .
232. **sbcorr_spy_ief**: 60/40 SPY/IEF while their 63-day correlation is negative; otherwise half in each only if above its 200-day on .
233. **tom_iwm**: Hold over the last trading day and first 3 days of each month on IWM.
234. **fomc_even_idx**: Hold only in even weeks (0, 2, 4, 6) of the FOMC meeting cycle on SPY/QQQ/IWM/DIA.
235. **rebal_flow_spy_tlt_3d**: Pension rebalancing flows: over the last 3 sessions of each month hold whichever of SPY/TLT is behind month-to-date on .
236. **pairlong_xly_xlp**: Long-only XLY/XLP pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts on .
237. **ibs_sectors_vt**: Buy when the close is in the bottom 20% of the day's range (IBS < 0.2), sell when IBS > 0.8 or after 5 days (positions sized to 10% target volatility) on the 9 SPDR sectors.
238. **sma200_sectors**: Hold each ETF while it closes above its 200-day average on the 9 SPDR sectors.
239. **golden_cross_sectors**: Hold while the 50-day average is above the 200-day on the 9 SPDR sectors.
240. **sma_band_sectors**: Hold above the 200-day with a 2% band to cut whipsaws on the 9 SPDR sectors.
241. **tsmom12_sectors**: Hold each ETF whose 12-month return (skip last month) is positive, monthly on the 9 SPDR sectors.
242. **trend_ens_sectors**: Exposure = share of 1/3/6/12-month returns that are positive, weekly on the 9 SPDR sectors.
243. **donchian55_sectors**: Turtle breakout: buy a 55-day high, sell a 20-day low on the 9 SPDR sectors.
244. **bb_breakout_sectors**: Buy a close above the upper 20-day band, sell at the middle band on the 9 SPDR sectors.
245. **keltner_sectors**: Buy a close above EMA(20)+2 ATR, sell below the EMA on the 9 SPDR sectors.
246. **macd_sectors**: Hold while MACD(12,26) is above its signal line and above zero on the 9 SPDR sectors.
247. **regslope_sectors**: Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 on the 9 SPDR sectors.
248. **effratio_sectors**: Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative on the 9 SPDR sectors.
249. **ddcontrol_sectors**: Hold, but step out after a 10% drawdown from the 1-year high until price retakes the 50-day on the 9 SPDR sectors.
250. **channel_pos_sectors**: Exposure = position inside the 6-month high-low channel when in the upper half, weekly on the 9 SPDR sectors.
251. **mom12_1_industries**: Hold the top 3 by 12-month return skipping the last month, monthly on 10 industry ETFs.
252. **sharpe_mom_industries**: Hold the top 3 by 6-month return / volatility if positive, monthly on 10 industry ETFs.
253. **mom13612w_industries**: Hold the top 3 by Keller's 13612W momentum if positive, monthly on 10 industry ETFs.
254. **lowvol_industries**: Hold the 3 least volatile (63-day) ETFs, monthly on 10 industry ETFs.
255. **near_high_industries**: Hold the 3 ETFs closest to their 52-week high, monthly on 10 industry ETFs.
256. **frog_industries**: Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on 10 industry ETFs.
257. **resid_mom_industries**: Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly on 10 industry ETFs.
258. **mom_accel_industries**: Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on 10 industry ETFs.
259. **mom_gate_industries**: Top 3 by 6-month return only while SPY is above its 200-day; else cash on 10 industry ETFs.
260. **faa_industries**: Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive on 10 industry ETFs.
261. **week_rev_industries**: Buy the 2 worst performers of the past week, rebalance weekly on 10 industry ETFs.
262. **lt_rev_industries**: Buy the 3 worst 3-year performers (skip last year), monthly on 10 industry ETFs.
263. **seasonal_xs_industries**: Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years on 10 industry ETFs.
264. **paa_countries**: Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on 18 country ETFs.
265. **canary_countries**: Keller DAA/BAA: hold the top 4 by 13612W momentum; each canary (EEM, IEF) with negative momentum moves half the book to the best of SHY/IEF/LQD on 18 country ETFs.
266. **rp_trend_countries**: Inverse-volatility weights across assets above their 200-day; downtrending share goes to cash on 18 country ETFs.
267. **vaa_g12_b1k2**: Keller VAA: hold the top 2 risky asset(s) by 13612W momentum only if fewer than 1 risky asset(s) are negative, else the best defensive bond ETF on .
268. **rs_spy_tlt_21**: Hold whichever of SPY or TLT has the higher 21-day return, weekly on .
269. **lead_hyg_20**: Hold SPY when high-yield credit rose over the last 20 days, else SHY on .
270. **volreg_qqq_ief**: Hold QQQ when QQQ's 20-day volatility is below its 1-year median, else IEF on .
271. **breadth_sectors_200_70**: Hold SPY when more than 70% of sectors are above their 200-day average, else IEF on .
272. **breadth_scaled_multi**: SPY weight = share of multi above their 200-day (in quarter steps), the rest in IEF on .
273. **sbcorr_qqq_tlt**: 60/40 QQQ/TLT while their 63-day correlation is negative; otherwise half in each only if above its 200-day on .
274. **tom_countries**: Hold over the last trading day and first 3 days of each month on 18 country ETFs.
275. **fomc_even_tlt**: Hold only in even weeks (0, 2, 4, 6) of the FOMC meeting cycle on TLT.
276. **rebal_flow_spy_tlt_8d**: Pension rebalancing flows: over the last 8 sessions of each month hold whichever of SPY/TLT is behind month-to-date on .
277. **pair_xlk_qqq**: Pairs trade XLK/QQQ: when the 20-day z-score of their price ratio passes 2, long the cheap leg and short the rich one until it reverts on .
278. **ibs_countries_vt**: Buy when the close is in the bottom 20% of the day's range (IBS < 0.2), sell when IBS > 0.8 or after 5 days (positions sized to 10% target volatility) on 18 country ETFs.
279. **sma10m_faber5**: Faber timing: hold each ETF above its 10-month (210-day) average, checked monthly on Faber's 5 asset classes.
280. **donchian20_faber5**: Short Turtle breakout: buy a 20-day high, sell a 10-day low on Faber's 5 asset classes.
281. **mom12_1_sectors_wk**: Hold the top 3 by 12-month return skipping the last month, weekly on the 9 SPDR sectors.
282. **sharpe_mom_sectors_wk**: Hold the top 3 by 6-month return / volatility if positive, weekly on the 9 SPDR sectors.
283. **mom13612w_sectors_wk**: Hold the top 3 by Keller's 13612W momentum if positive, weekly on the 9 SPDR sectors.
284. **lowvol_sectors_wk**: Hold the 3 least volatile (63-day) ETFs, weekly on the 9 SPDR sectors.
285. **near_high_sectors_wk**: Hold the 3 ETFs closest to their 52-week high, weekly on the 9 SPDR sectors.
286. **frog_sectors_wk**: Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), weekly on the 9 SPDR sectors.
287. **resid_mom_sectors_mt**: Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
288. **mom_accel_sectors_wk**: Hold the top 3 by momentum acceleration (6m return minus prior 6m), weekly on the 9 SPDR sectors.
289. **mom_gate_sectors_wk**: Top 3 by 6-month return only while SPY is above its 200-day; else cash on the 9 SPDR sectors.
290. **faa_sectors_wk**: Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive on the 9 SPDR sectors.
291. **week_rev_sectors_mt**: Buy the 2 worst performers of the past week, rebalance weekly (only while SPY is above its 200-day) on the 9 SPDR sectors.
292. **lt_rev_sectors_mt**: Buy the 3 worst 3-year performers (skip last year), monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
293. **seasonal_xs_sectors_mt**: Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years (only while SPY is above its 200-day) on the 9 SPDR sectors.
294. **paa_faber5**: Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on Faber's 5 asset classes.
295. **canary_faber5**: Keller DAA/BAA: hold the top 4 by 13612W momentum; each canary (EEM, IEF) with negative momentum moves half the book to the best of SHY/IEF/LQD on Faber's 5 asset classes.
296. **rp_trend_faber5**: Inverse-volatility weights across assets above their 200-day; downtrending share goes to cash on Faber's 5 asset classes.
297. **vaa_g12_b2k1**: Keller VAA: hold the top 1 risky asset(s) by 13612W momentum only if fewer than 2 risky asset(s) are negative, else the best defensive bond ETF on .
298. **lead_xhb_20**: Hold SPY when homebuilders rose over the last 20 days, else SHY on .
299. **volreg_iwm_ief**: Hold IWM when IWM's 20-day volatility is below its 1-year median, else IEF on .
300. **breadth_countries_200_50**: Hold SPY when more than 50% of countries are above their 200-day average, else IEF on .
301. **breadth_scaled_industries**: SPY weight = share of industries above their 200-day (in quarter steps), the rest in IEF on .
302. **sbcorr_efa_ief**: 60/40 EFA/IEF while their 63-day correlation is negative; otherwise half in each only if above its 200-day on .
303. **rebal_flow_spy_ief_3d**: Pension rebalancing flows: over the last 3 sessions of each month hold whichever of SPY/IEF is behind month-to-date on .
304. **pairlong_xlk_qqq**: Long-only XLK/QQQ pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts on .
305. **ibs_bonds_vt**: Buy when the close is in the bottom 20% of the day's range (IBS < 0.2), sell when IBS > 0.8 or after 5 days (positions sized to 10% target volatility) on 8 bond ETFs.
306. **sma10m_sectors**: Faber timing: hold each ETF above its 10-month (210-day) average, checked monthly on the 9 SPDR sectors.
307. **donchian20_sectors**: Short Turtle breakout: buy a 20-day high, sell a 10-day low on the 9 SPDR sectors.
308. **mom12_1_sectors_mt**: Hold the top 3 by 12-month return skipping the last month, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
309. **sharpe_mom_sectors_mt**: Hold the top 3 by 6-month return / volatility if positive, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
310. **mom13612w_sectors_mt**: Hold the top 3 by Keller's 13612W momentum if positive, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
311. **lowvol_sectors_mt**: Hold the 3 least volatile (63-day) ETFs, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
312. **near_high_sectors_mt**: Hold the 3 ETFs closest to their 52-week high, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
313. **frog_sectors_mt**: Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
314. **mom_accel_sectors_mt**: Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
315. **faa_sectors_mt**: Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive (only while SPY is above its 200-day) on the 9 SPDR sectors.
316. **vaa_g12_b2k2**: Keller VAA: hold the top 2 risky asset(s) by 13612W momentum only if fewer than 2 risky asset(s) are negative, else the best defensive bond ETF on .
317. **lead_xrt_20**: Hold SPY when retailers rose over the last 20 days, else SHY on .
318. **volreg_efa_ief**: Hold EFA when EFA's 20-day volatility is below its 1-year median, else IEF on .
319. **breadth_countries_50_50**: Hold SPY when more than 50% of countries are above their 50-day average, else IEF on .
320. **rebal_flow_spy_ief_8d**: Pension rebalancing flows: over the last 8 sessions of each month hold whichever of SPY/IEF is behind month-to-date on .
321. **pair_efa_eem**: Pairs trade EFA/EEM: when the 20-day z-score of their price ratio passes 2, long the cheap leg and short the rich one until it reverts on .
322. **ibs_commod_vt**: Buy when the close is in the bottom 20% of the day's range (IBS < 0.2), sell when IBS > 0.8 or after 5 days (positions sized to 10% target volatility) on 6 commodity ETFs.
323. **mom3_global_eq**: Hold the top 3 by 3-month return, monthly on 6 global equity ETFs.
324. **mom13612w_safe_sectors**: Top 3 by 13612W momentum; slots with negative momentum go to IEF/SHY on the 9 SPDR sectors.
325. **faa_safe_multi**: Keller FAA with IEF as the safe slot when momentum is negative on a 10-ETF multi-asset set.
326. **vaa_sectors_b1k1**: Keller VAA: hold the top 1 risky asset(s) by 13612W momentum only if fewer than 1 risky asset(s) are negative, else the best defensive bond ETF on .
327. **lead_xme_20**: Hold SPY when metals & mining rose over the last 20 days, else SHY on .
328. **volreg_eem_ief**: Hold EEM when EEM's 20-day volatility is below its 1-year median, else IEF on .
329. **breadth_countries_200_70**: Hold SPY when more than 70% of countries are above their 200-day average, else IEF on .
330. **rebal_flow_qqq_tlt_3d**: Pension rebalancing flows: over the last 3 sessions of each month hold whichever of QQQ/TLT is behind month-to-date on .
331. **pairlong_efa_eem**: Long-only EFA/EEM pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts on .
332. **ibs_gld_vt**: Buy when the close is in the bottom 20% of the day's range (IBS < 0.2), sell when IBS > 0.8 or after 5 days (positions sized to 10% target volatility) on GLD.
333. **mom13612w_safe_countries**: Top 3 by 13612W momentum; slots with negative momentum go to IEF/SHY on 18 country ETFs.
334. **faa_safe_global_eq**: Keller FAA with IEF as the safe slot when momentum is negative on 6 global equity ETFs.
335. **vaa_sectors_b1k2**: Keller VAA: hold the top 2 risky asset(s) by 13612W momentum only if fewer than 1 risky asset(s) are negative, else the best defensive bond ETF on .
336. **lead_tlt_20**: Hold SPY when long Treasuries (inverted) rose (fell) over the last 20 days, else SHY on .
337. **volreg_spy_tlt_gld**: Hold SPY/QQQ when SPY's 20-day volatility is below its 1-year median, else TLT/GLD on .
338. **breadth_multi_200_50**: Hold SPY when more than 50% of multi are above their 200-day average, else IEF on .
339. **rebal_flow_qqq_tlt_5d**: Pension rebalancing flows: over the last 5 sessions of each month hold whichever of QQQ/TLT is behind month-to-date on .
340. **pair_spy_dia**: Pairs trade SPY/DIA: when the 20-day z-score of their price ratio passes 2, long the cheap leg and short the rich one until it reverts on .
341. **ibs_eem_vt**: Buy when the close is in the bottom 20% of the day's range (IBS < 0.2), sell when IBS > 0.8 or after 5 days (positions sized to 10% target volatility) on EEM.
342. **mom13612w_safe_faber5**: Top 3 by 13612W momentum; slots with negative momentum go to IEF/SHY on Faber's 5 asset classes.
343. **vaa_sectors_b2k1**: Keller VAA: hold the top 1 risky asset(s) by 13612W momentum only if fewer than 2 risky asset(s) are negative, else the best defensive bond ETF on .
344. **lead_gld_20**: Hold SPY when gold (inverted) rose (fell) over the last 20 days, else SHY on .
345. **volreg_tlt_shy**: Hold TLT when TLT's 20-day volatility is below its 1-year median, else SHY on .
346. **breadth_multi_50_50**: Hold SPY when more than 50% of multi are above their 50-day average, else IEF on .
347. **rebal_flow_qqq_tlt_8d**: Pension rebalancing flows: over the last 8 sessions of each month hold whichever of QQQ/TLT is behind month-to-date on .
348. **pairlong_spy_dia**: Long-only SPY/DIA pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts on .
349. **ibs_efa_vt**: Buy when the close is in the bottom 20% of the day's range (IBS < 0.2), sell when IBS > 0.8 or after 5 days (positions sized to 10% target volatility) on EFA.
350. **vaa_sectors_b2k2**: Keller VAA: hold the top 2 risky asset(s) by 13612W momentum only if fewer than 2 risky asset(s) are negative, else the best defensive bond ETF on .
351. **lead_kre_20**: Hold SPY when regional banks rose over the last 20 days, else SHY on .
352. **volreg_gld_shy**: Hold GLD when GLD's 20-day volatility is below its 1-year median, else SHY on .
353. **breadth_multi_200_70**: Hold SPY when more than 70% of multi are above their 200-day average, else IEF on .
354. **rebal_flow_iwm_tlt_3d**: Pension rebalancing flows: over the last 3 sessions of each month hold whichever of IWM/TLT is behind month-to-date on .
355. **pair_xlu_xlp**: Pairs trade XLU/XLP: when the 20-day z-score of their price ratio passes 2, long the cheap leg and short the rich one until it reverts on .
356. **lead_smh_20**: Hold SPY when semiconductors rose over the last 20 days, else SHY on .
357. **volreg_vnq_ief**: Hold VNQ when VNQ's 20-day volatility is below its 1-year median, else IEF on .
358. **breadth_industries_200_50**: Hold SPY when more than 50% of industries are above their 200-day average, else IEF on .
359. **rebal_flow_iwm_tlt_5d**: Pension rebalancing flows: over the last 5 sessions of each month hold whichever of IWM/TLT is behind month-to-date on .
360. **pairlong_xlu_xlp**: Long-only XLU/XLP pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts on .
361. **lead_eem_20**: Hold SPY when emerging markets rose over the last 20 days, else SHY on .
362. **breadth_industries_50_50**: Hold SPY when more than 50% of industries are above their 50-day average, else IEF on .
363. **rebal_flow_iwm_tlt_8d**: Pension rebalancing flows: over the last 8 sessions of each month hold whichever of IWM/TLT is behind month-to-date on .
364. **pair_ief_tlt**: Pairs trade IEF/TLT: when the 20-day z-score of their price ratio passes 2, long the cheap leg and short the rich one until it reverts on .
365. **lead_xly_20**: Hold SPY when consumer discretionary rose over the last 20 days, else SHY on .
366. **breadth_industries_200_70**: Hold SPY when more than 70% of industries are above their 200-day average, else IEF on .
367. **rebal_flow_efa_ief_3d**: Pension rebalancing flows: over the last 3 sessions of each month hold whichever of EFA/IEF is behind month-to-date on .
368. **pairlong_ief_tlt**: Long-only IEF/TLT pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts on .
369. **lead_dbc_20**: Hold SPY when commodities (inverted) rose (fell) over the last 20 days, else SHY on .
370. **rebal_flow_efa_ief_5d**: Pension rebalancing flows: over the last 5 sessions of each month hold whichever of EFA/IEF is behind month-to-date on .
371. **pair_gld_gdx**: Pairs trade GLD/GDX: when the 20-day z-score of their price ratio passes 2, long the cheap leg and short the rich one until it reverts on .
372. **lead_xlu_20**: Hold SPY when utilities (inverted) rose (fell) over the last 20 days, else SHY on .
373. **pairlong_gld_gdx**: Long-only GLD/GDX pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts on .
374. **rsi2_spy**: Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 on SPY.
375. **cumrsi_spy**: Buy when 2-day cumulative RSI(2) < 35 above the 200-day, sell on RSI(2) > 65 on SPY.
376. **ibs_rsi_spy**: Buy when IBS < 0.25 AND RSI(2) < 25 above the 200-day; exit on IBS > 0.75 or RSI > 70 on SPY.
377. **pctb_spy**: Buy after 3 closes with Bollinger %b < 0.2 above the 200-day, sell at %b > 0.8 on SPY.
378. **double7_spy**: Buy a 7-day closing low above the 200-day, sell at a 7-day closing high on SPY.
379. **3day_lows_spy**: Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day on SPY.
380. **down3_spy**: Buy after 3 straight down closes above the 200-day, sell on the first up close on SPY.
381. **zscore_spy**: Buy when price is 1.5 std below its 10-day mean (above the 200-day), sell at the mean on SPY.
382. **willr_spy**: Buy when Williams %R(10) < -90 above the 200-day, sell above -30 on SPY.
383. **stoch_spy**: Buy when Stochastic %K(14) < 10 above the 200-day, sell above 60 on SPY.
384. **pullback5_spy**: Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high on SPY.
385. **lowerbb_spy**: Buy a close below the lower 20-day Bollinger band, sell at the middle band on SPY.
386. **capit_spy**: Buy a 2-sigma down day on 1.5x normal volume, hold 5 days on SPY.
387. **volspike_spy**: Buy when 5-day volatility is in its top 10% for the year and price is under its 10-day average; sell above it on SPY.
388. **gapdown_spy**: Buy a gap down below yesterday's low that closes red, above the 200-day; sell above yesterday's high on SPY.
389. **nr7_spy**: Buy an NR7 inside day above the 200-day, sell on a close above the prior high on SPY.
390. **weeklow_spy**: Buy a close below last week's low above the 200-day, sell above the prior day's high on SPY.
391. **turn_tue_spy**: Buy a down Monday close above the 200-day, sell Tuesday's close on SPY.
392. **ibs_trend_spy**: IBS < 0.2 entry only above the 200-day; exit IBS > 0.8 or 5 days on SPY.
393. **sma200_countries**: Hold each ETF while it closes above its 200-day average on 18 country ETFs.
394. **golden_cross_countries**: Hold while the 50-day average is above the 200-day on 18 country ETFs.
395. **sma_band_countries**: Hold above the 200-day with a 2% band to cut whipsaws on 18 country ETFs.
396. **tsmom12_countries**: Hold each ETF whose 12-month return (skip last month) is positive, monthly on 18 country ETFs.
397. **trend_ens_countries**: Exposure = share of 1/3/6/12-month returns that are positive, weekly on 18 country ETFs.
398. **donchian55_countries**: Turtle breakout: buy a 55-day high, sell a 20-day low on 18 country ETFs.
399. **bb_breakout_countries**: Buy a close above the upper 20-day band, sell at the middle band on 18 country ETFs.
400. **keltner_countries**: Buy a close above EMA(20)+2 ATR, sell below the EMA on 18 country ETFs.
401. **macd_countries**: Hold while MACD(12,26) is above its signal line and above zero on 18 country ETFs.
402. **regslope_countries**: Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 on 18 country ETFs.
403. **effratio_countries**: Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative on 18 country ETFs.
404. **ddcontrol_countries**: Hold, but step out after a 10% drawdown from the 1-year high until price retakes the 50-day on 18 country ETFs.
405. **channel_pos_countries**: Exposure = position inside the 6-month high-low channel when in the upper half, weekly on 18 country ETFs.
406. **sharpe_mom_style**: Hold the top 3 by 6-month return / volatility if positive, monthly on US style ETFs (value/growth/size).
407. **mom13612w_style**: Hold the top 3 by Keller's 13612W momentum if positive, monthly on US style ETFs (value/growth/size).
408. **lowvol_style**: Hold the 3 least volatile (63-day) ETFs, monthly on US style ETFs (value/growth/size).
409. **near_high_style**: Hold the 3 ETFs closest to their 52-week high, monthly on US style ETFs (value/growth/size).
410. **frog_style**: Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on US style ETFs (value/growth/size).
411. **resid_mom_style**: Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly on US style ETFs (value/growth/size).
412. **mom_accel_style**: Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on US style ETFs (value/growth/size).
413. **mom_gate_style**: Top 3 by 6-month return only while SPY is above its 200-day; else cash on US style ETFs (value/growth/size).
414. **faa_style**: Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive on US style ETFs (value/growth/size).
415. **week_rev_style**: Buy the 2 worst performers of the past week, rebalance weekly on US style ETFs (value/growth/size).
416. **lt_rev_style**: Buy the 3 worst 3-year performers (skip last year), monthly on US style ETFs (value/growth/size).
417. **seasonal_xs_style**: Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years on US style ETFs (value/growth/size).
418. **minvar_trend_sectors**: Long-only minimum-variance (shrunk covariance) across assets above their 200-day, monthly on the 9 SPDR sectors.
419. **tom_spy**: Hold over the last trading day and first 3 days of each month on SPY.
420. **payday_idx**: Hold around the 15th (semi-monthly payroll inflows) on SPY/QQQ/IWM/DIA.
421. **opex_idx**: Hold only during monthly options-expiration week on SPY/QQQ/IWM/DIA.
422. **season_halloween_multi**: Hold SPY/QQQ/IWM in months [11, 12, 1, 2, 3, 4], otherwise IEF/TLT on .
423. **rsi2_spy_vt**: Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 (positions sized to 10% target volatility) on SPY.
424. **cumrsi_spy_vt**: Buy when 2-day cumulative RSI(2) < 35 above the 200-day, sell on RSI(2) > 65 (positions sized to 10% target volatility) on SPY.
425. **ibs_rsi_spy_vt**: Buy when IBS < 0.25 AND RSI(2) < 25 above the 200-day; exit on IBS > 0.75 or RSI > 70 (positions sized to 10% target volatility) on SPY.
426. **pctb_spy_vt**: Buy after 3 closes with Bollinger %b < 0.2 above the 200-day, sell at %b > 0.8 (positions sized to 10% target volatility) on SPY.
427. **double7_spy_vt**: Buy a 7-day closing low above the 200-day, sell at a 7-day closing high (positions sized to 10% target volatility) on SPY.
428. **3day_lows_spy_vt**: Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day (positions sized to 10% target volatility) on SPY.
429. **down3_spy_vt**: Buy after 3 straight down closes above the 200-day, sell on the first up close (positions sized to 10% target volatility) on SPY.
430. **zscore_spy_vt**: Buy when price is 1.5 std below its 10-day mean (above the 200-day), sell at the mean (positions sized to 10% target volatility) on SPY.
431. **willr_spy_vt**: Buy when Williams %R(10) < -90 above the 200-day, sell above -30 (positions sized to 10% target volatility) on SPY.
432. **stoch_spy_vt**: Buy when Stochastic %K(14) < 10 above the 200-day, sell above 60 (positions sized to 10% target volatility) on SPY.
433. **pullback5_spy_vt**: Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high (positions sized to 10% target volatility) on SPY.
434. **lowerbb_spy_vt**: Buy a close below the lower 20-day Bollinger band, sell at the middle band (positions sized to 10% target volatility) on SPY.
435. **capit_spy_vt**: Buy a 2-sigma down day on 1.5x normal volume, hold 5 days (positions sized to 10% target volatility) on SPY.
436. **volspike_spy_vt**: Buy when 5-day volatility is in its top 10% for the year and price is under its 10-day average; sell above it (positions sized to 10% target volatility) on SPY.
437. **gapdown_spy_vt**: Buy a gap down below yesterday's low that closes red, above the 200-day; sell above yesterday's high (positions sized to 10% target volatility) on SPY.
438. **nr7_spy_vt**: Buy an NR7 inside day above the 200-day, sell on a close above the prior high (positions sized to 10% target volatility) on SPY.
439. **weeklow_spy_vt**: Buy a close below last week's low above the 200-day, sell above the prior day's high (positions sized to 10% target volatility) on SPY.
440. **turn_tue_spy_vt**: Buy a down Monday close above the 200-day, sell Tuesday's close (positions sized to 10% target volatility) on SPY.
441. **ibs_trend_spy_vt**: IBS < 0.2 entry only above the 200-day; exit IBS > 0.8 or 5 days (positions sized to 10% target volatility) on SPY.
442. **sma200_commod**: Hold each ETF while it closes above its 200-day average on 6 commodity ETFs.
443. **golden_cross_commod**: Hold while the 50-day average is above the 200-day on 6 commodity ETFs.
444. **sma_band_commod**: Hold above the 200-day with a 2% band to cut whipsaws on 6 commodity ETFs.
445. **tsmom12_commod**: Hold each ETF whose 12-month return (skip last month) is positive, monthly on 6 commodity ETFs.
446. **trend_ens_commod**: Exposure = share of 1/3/6/12-month returns that are positive, weekly on 6 commodity ETFs.
447. **donchian55_commod**: Turtle breakout: buy a 55-day high, sell a 20-day low on 6 commodity ETFs.
448. **bb_breakout_commod**: Buy a close above the upper 20-day band, sell at the middle band on 6 commodity ETFs.
449. **keltner_commod**: Buy a close above EMA(20)+2 ATR, sell below the EMA on 6 commodity ETFs.
450. **macd_commod**: Hold while MACD(12,26) is above its signal line and above zero on 6 commodity ETFs.
451. **regslope_commod**: Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 on 6 commodity ETFs.
452. **effratio_commod**: Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative on 6 commodity ETFs.
453. **ddcontrol_commod**: Hold, but step out after a 10% drawdown from the 1-year high until price retakes the 50-day on 6 commodity ETFs.
454. **channel_pos_commod**: Exposure = position inside the 6-month high-low channel when in the upper half, weekly on 6 commodity ETFs.
455. **sharpe_mom_factors**: Hold the top 2 by 6-month return / volatility if positive, monthly on US factor ETFs.
456. **mom13612w_factors**: Hold the top 2 by Keller's 13612W momentum if positive, monthly on US factor ETFs.
457. **lowvol_factors**: Hold the 3 least volatile (63-day) ETFs, monthly on US factor ETFs.
458. **near_high_factors**: Hold the 3 ETFs closest to their 52-week high, monthly on US factor ETFs.
459. **frog_factors**: Hold top 2 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on US factor ETFs.
460. **resid_mom_factors**: Hold the top 2 by 12-month SPY-residual momentum / residual vol, monthly on US factor ETFs.
461. **mom_accel_factors**: Hold the top 2 by momentum acceleration (6m return minus prior 6m), monthly on US factor ETFs.
462. **mom_gate_factors**: Top 3 by 6-month return only while SPY is above its 200-day; else cash on US factor ETFs.
463. **faa_factors**: Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 2 if positive on US factor ETFs.
464. **week_rev_factors**: Buy the 2 worst performers of the past week, rebalance weekly on US factor ETFs.
465. **lt_rev_factors**: Buy the 3 worst 3-year performers (skip last year), monthly on US factor ETFs.
466. **seasonal_xs_factors**: Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years on US factor ETFs.
467. **minvar_trend_countries**: Long-only minimum-variance (shrunk covariance) across assets above their 200-day, monthly on 18 country ETFs.
468. **tom_tlt**: Hold over the last trading day and first 3 days of each month on TLT.
469. **payday_tlt**: Hold around the 15th (semi-monthly payroll inflows) on TLT.
470. **opex_tlt**: Hold only during monthly options-expiration week on TLT.
471. **season_energy_spring**: Hold XLE/XLB in months [2, 3, 4, 5], otherwise XLP/XLU on .
472. **rsi2_qqq**: Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 on QQQ.
473. **cumrsi_qqq**: Buy when 2-day cumulative RSI(2) < 35 above the 200-day, sell on RSI(2) > 65 on QQQ.
474. **ibs_rsi_qqq**: Buy when IBS < 0.25 AND RSI(2) < 25 above the 200-day; exit on IBS > 0.75 or RSI > 70 on QQQ.
475. **pctb_qqq**: Buy after 3 closes with Bollinger %b < 0.2 above the 200-day, sell at %b > 0.8 on QQQ.
476. **double7_qqq**: Buy a 7-day closing low above the 200-day, sell at a 7-day closing high on QQQ.
477. **3day_lows_qqq**: Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day on QQQ.
478. **down3_qqq**: Buy after 3 straight down closes above the 200-day, sell on the first up close on QQQ.
479. **zscore_qqq**: Buy when price is 1.5 std below its 10-day mean (above the 200-day), sell at the mean on QQQ.
480. **willr_qqq**: Buy when Williams %R(10) < -90 above the 200-day, sell above -30 on QQQ.
481. **stoch_qqq**: Buy when Stochastic %K(14) < 10 above the 200-day, sell above 60 on QQQ.
482. **pullback5_qqq**: Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high on QQQ.
483. **lowerbb_qqq**: Buy a close below the lower 20-day Bollinger band, sell at the middle band on QQQ.
484. **capit_qqq**: Buy a 2-sigma down day on 1.5x normal volume, hold 5 days on QQQ.
485. **volspike_qqq**: Buy when 5-day volatility is in its top 10% for the year and price is under its 10-day average; sell above it on QQQ.
486. **gapdown_qqq**: Buy a gap down below yesterday's low that closes red, above the 200-day; sell above yesterday's high on QQQ.
487. **nr7_qqq**: Buy an NR7 inside day above the 200-day, sell on a close above the prior high on QQQ.
488. **weeklow_qqq**: Buy a close below last week's low above the 200-day, sell above the prior day's high on QQQ.
489. **turn_tue_qqq**: Buy a down Monday close above the 200-day, sell Tuesday's close on QQQ.
490. **ibs_trend_qqq**: IBS < 0.2 entry only above the 200-day; exit IBS > 0.8 or 5 days on QQQ.
491. **sma200_bonds**: Hold each ETF while it closes above its 200-day average on 8 bond ETFs.
492. **golden_cross_bonds**: Hold while the 50-day average is above the 200-day on 8 bond ETFs.
493. **sma_band_bonds**: Hold above the 200-day with a 2% band to cut whipsaws on 8 bond ETFs.
494. **tsmom12_bonds**: Hold each ETF whose 12-month return (skip last month) is positive, monthly on 8 bond ETFs.
495. **trend_ens_bonds**: Exposure = share of 1/3/6/12-month returns that are positive, weekly on 8 bond ETFs.
496. **donchian55_bonds**: Turtle breakout: buy a 55-day high, sell a 20-day low on 8 bond ETFs.
497. **bb_breakout_bonds**: Buy a close above the upper 20-day band, sell at the middle band on 8 bond ETFs.
498. **keltner_bonds**: Buy a close above EMA(20)+2 ATR, sell below the EMA on 8 bond ETFs.
499. **macd_bonds**: Hold while MACD(12,26) is above its signal line and above zero on 8 bond ETFs.
500. **regslope_bonds**: Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 on 8 bond ETFs.
