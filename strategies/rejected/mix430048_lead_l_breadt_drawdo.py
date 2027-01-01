"""Backlog idea #430048 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_xly_20_sso_shy; g_bscaled_style_200_tqqq_shy; g_ddc_tqqq_8_20.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430048
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_xly_20_sso_shy; g_bscaled_style_200_tqqq_shy; g_ddc_tqqq_8_20."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "SSO", "SHY", "IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "TQQQ"]
    trade_symbols = ["SSO", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLY', 'SSO', 'SHY'], 'params': {'leader': 'XLY', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.08, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
