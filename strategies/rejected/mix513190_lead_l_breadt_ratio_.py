"""Backlog idea #513190 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_xly_63_sso_shy; g_bscaled_multi_200_tqqq_ief; g_ratio_xrt_xlp_50_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513190
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_xly_63_sso_shy; g_bscaled_multi_200_tqqq_ief; g_ratio_xrt_xlp_50_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "SSO", "SHY", "SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ", "XRT", "XLP", "QLD"]
    trade_symbols = ["SSO", "SHY", "TQQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLY', 'SSO', 'SHY'], 'params': {'leader': 'XLY', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'QLD', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
