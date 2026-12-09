"""Named ETF sets and rule kinds shared by the backlog seed and the evolver."""

U = {
    "spy": ["SPY"], "qqq": ["QQQ"], "iwm": ["IWM"], "dia": ["DIA"], "tlt": ["TLT"], "gld": ["GLD"],
    "eem": ["EEM"], "efa": ["EFA"], "ief": ["IEF"], "hyg": ["HYG"], "vnq": ["VNQ"], "dbc": ["DBC"],
    "idx": ["SPY", "QQQ", "IWM", "DIA"],
    "sectors": ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"],
    "industries": ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"],
    "countries": ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL",
                  "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"],
    "bonds": ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB"],
    "commod": ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"],
    "multi": ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"],
    "faber5": ["SPY", "EFA", "IEF", "VNQ", "DBC"],
    "global_eq": ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ"],
    "style": ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY"],
    "factors": ["MTUM", "QUAL", "USMV", "VLUE", "SIZE", "SPY"],
    "defensive": ["XLP", "XLU", "XLV", "TLT", "GLD"],
    # added 2026-12-09 (beat-the-market push): equity sets concentrated in the market's growth leaders
    "growth": ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"],
    "sectors_plus": ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH"],
}
# daily leverage of leveraged ETFs (research_queue.max_etf_leverage decides which ideas may use them)
LEVERAGE = {"SSO": 2, "QLD": 2, "UPRO": 3, "TQQQ": 3}
UNAME = {"spy": "SPY", "qqq": "QQQ", "iwm": "IWM", "dia": "DIA", "tlt": "TLT", "gld": "GLD", "eem": "EEM",
         "efa": "EFA", "ief": "IEF", "hyg": "HYG", "vnq": "VNQ", "dbc": "DBC", "idx": "SPY/QQQ/IWM/DIA",
         "sectors": "the 9 SPDR sectors", "industries": "10 industry ETFs", "countries": "18 country ETFs",
         "bonds": "8 bond ETFs", "commod": "6 commodity ETFs", "multi": "a 10-ETF multi-asset set",
         "faber5": "Faber's 5 asset classes", "global_eq": "6 global equity ETFs",
         "style": "US style ETFs (value/growth/size)", "factors": "US factor ETFs", "defensive": "defensive assets",
         "growth": "6 growth-heavy equity ETFs", "sectors_plus": "the 9 sectors plus QQQ and SMH"}

KIND = {f: k for k, fs in {
    "trend": ["sma_trend", "sma_cross", "sma_band", "tsmom", "trend_ensemble", "donchian", "bollinger_breakout",
              "keltner_breakout", "macd_trend", "regression_trend", "efficiency_trend", "drawdown_control",
              "channel_position"],
    "mr": ["rsi_reversion", "cumulative_rsi", "ibs_reversion", "ibs_rsi_combo", "pctb_reversion", "double_seven",
           "three_day_lows", "down_streak", "zscore_reversion", "williams_r", "stochastic_reversion",
           "pullback_in_trend", "lower_band_touch", "capitulation", "vol_spike_reversion", "gap_down_reversion",
           "nr7_breakout", "weekly_low_reversion", "turnaround_tuesday"],
    "cal": ["turn_of_month", "mid_month_payday", "opex_week", "day_of_week", "seasonal_switch",
            "month_end_rebalance_flow", "fomc_cycle"],
    "xs": ["same_month_seasonality", "xs_momentum", "xs_riskadj_momentum", "xs_13612w", "xs_low_vol",
           "xs_reversal", "xs_52w_high", "xs_frog_in_pan", "xs_residual_momentum", "xs_long_term_reversal",
           "xs_momentum_acceleration", "xs_momentum_trend_gate", "xs_ma_distance", "xs_low_max", "generalized_momentum", "protective_aa",
           "vigilant_aa", "canary_aa", "risk_parity_trend", "min_variance_trend"],
    "regime": ["vix_term_structure", "sma_switch", "relative_strength_switch", "ratio_regime", "lead_lag", "vol_regime", "trend_and_vol",
               "breadth_regime", "breadth_scaled", "stock_bond_corr_regime", "cross_asset_tsmom"],
    "pairs": ["pairs_reversion"]}.items() for f in fs}


# markets a rule can be moved to when a near-miss is mutated (same kind of asset set)
SIBLINGS = [["idx", "spy", "qqq", "iwm", "dia"], ["multi", "faber5", "global_eq"],
            ["sectors", "industries", "countries"], ["bonds", "tlt", "ief"], ["commod", "gld"],
            ["style", "factors"], ["eem", "efa"], ["growth", "sectors_plus", "sectors"]]

# rules added 2026-12-09 for Jaylen's 50 strategy categories (autotrader/price_action.py)
KIND.update({f: k for k, fs in {
    "trend": ["breakout_volume", "breakout_retest", "trendline", "market_structure", "macd_cross", "ema_cross",
              "ema_trend", "adx_trend", "ichimoku", "supertrend", "displacement", "bb_squeeze"],
    "mr": ["sr_bounce", "demand_zone", "fvg_retrace", "order_block", "structure_block", "liquidity_sweep",
           "candle_pattern", "rsi_divergence", "premium_discount", "regression_channel", "grid_ladder"],
    "cal": ["macro_announcement"],
    "pairs": ["stat_arb_residual", "pairs_ols"]}.items() for f in fs})
