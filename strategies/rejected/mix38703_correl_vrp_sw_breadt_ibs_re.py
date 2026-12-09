"""Backlog idea #38703 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_28385; c5_vrp_switch_tqqq_shy_tqqq_shy; g_bscaled_style_200_sso_shy; c5_ov_time_exit_g_ibs_smh_0p1_0p7_5_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38703
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_28385; c5_vrp_switch_tqqq_shy_tqqq_shy; g_bscaled_style_200_sso_shy; c5_ov_time_exit_g_ibs_smh_0p1_0p7_5_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "IEF", "^VIX", "SPY", "TQQQ", "SHY", "IWD", "IWF", "IWN", "IWO", "MDY", "SSO", "SMH"]
    trade_symbols = ["DIA", "IEF", "TQQQ", "SHY", "SSO", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['DIA', 'IEF']}, {'family': 'vrp_switch', 'symbols': ['^VIX', 'SPY', 'TQQQ', 'SHY'], 'params': {'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'SSO', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'target': 'SSO', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
