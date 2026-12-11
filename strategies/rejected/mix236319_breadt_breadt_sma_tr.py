"""Backlog idea #236319 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_bscaled_multi_200_tqqq_ief; g_breadth_multi_200_60_tqqq_ief; g_sma_tqqq_250_d.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236319
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_bscaled_multi_200_tqqq_ief; g_breadth_multi_200_60_tqqq_ief; g_sma_tqqq_250_d."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.6, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 250, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
