"""Backlog idea #236219 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp11_tug_of_war_regime_133591; g_breadth_multi_200_50_tqqq_ief; g_sma_tqqq_50_d.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236219
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp11_tug_of_war_regime_133591; g_breadth_multi_200_50_tqqq_ief; g_sma_tqqq_50_d."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "QQQ", "TLT", "SPY", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "IEF", "TQQQ"]
    trade_symbols = ["QQQ", "TLT", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['DIA', 'QQQ', 'TLT'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'TLT', 'n': 5, 'mode': 'divergence', 'ma': 200, 'thr': 0.02, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
