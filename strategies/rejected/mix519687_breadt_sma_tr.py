"""Backlog idea #519687 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_breadth_multi_200_50_tqqq_ief; g_sma_qld_200_w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519687
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_breadth_multi_200_50_tqqq_ief; g_sma_qld_200_w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_trend', 'symbols': ['QLD'], 'params': {'n': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
