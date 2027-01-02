"""Backlog idea #519700 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xly_xlp_200_upro_ief; g_lead_hyg_63_tqqq_ief; g_bscaled_multi_200_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519700
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xly_xlp_200_upro_ief; g_lead_hyg_63_tqqq_ief; g_bscaled_multi_200_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "XLP", "UPRO", "IEF", "HYG", "TQQQ", "SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "SHY"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'UPRO', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
