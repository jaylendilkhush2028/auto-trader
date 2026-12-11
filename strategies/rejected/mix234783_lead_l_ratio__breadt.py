"""Backlog idea #234783 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_xlu_63_sso_ief; g_ratio_xhb_spy_50_upro_shy; g_bscaled_multi_200_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234783
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_xlu_63_sso_ief; g_ratio_xhb_spy_50_upro_shy; g_bscaled_multi_200_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLU", "SSO", "IEF", "XHB", "SPY", "UPRO", "SHY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "QLD"]
    trade_symbols = ["SSO", "IEF", "UPRO", "SHY", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'SSO', 'IEF'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'UPRO', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
