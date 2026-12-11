"""Backlog idea #234679 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_bscaled_multi_200_qld_shy; g_breadth_multi_200_50_qld_ief; g_lead_xlu_20_sso_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234679
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_bscaled_multi_200_qld_shy; g_breadth_multi_200_50_qld_ief; g_lead_xlu_20_sso_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "QLD", "SHY", "XLU", "SSO"]
    trade_symbols = ["QLD", "SHY", "IEF", "SSO"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['XLU', 'SSO', 'SHY'], 'params': {'leader': 'XLU', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': True}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': True}
    overlays = []
