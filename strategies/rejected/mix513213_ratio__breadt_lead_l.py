"""Backlog idea #513213 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xrt_xlp_200_tqqq_shy; g_bscaled_multi_200_upro_ief; g_lead_xlu_63_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513213
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xrt_xlp_200_tqqq_shy; g_bscaled_multi_200_upro_ief; g_lead_xlu_63_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "XLP", "TQQQ", "SHY", "SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "UPRO", "XLU", "SSO"]
    trade_symbols = ["TQQQ", "SHY", "UPRO", "IEF", "SSO"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'TQQQ', 'SHY'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'UPRO'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'UPRO', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'lead_lag', 'symbols': ['XLU', 'SSO', 'IEF'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
