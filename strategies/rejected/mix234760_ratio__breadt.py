"""Backlog idea #234760 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_ratio_smh_spy_200_qld_shy; g_breadth_multi_200_60_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234760
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_ratio_smh_spy_200_qld_shy; g_breadth_multi_200_60_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "QLD", "SHY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'QLD', 'SHY'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.6, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
