"""Backlog idea #325411 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_200_tqqq_ief; sp18_sma_switch_213888; sp18_trend_and_vol_214291.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325411
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_200_tqqq_ief; sp18_sma_switch_213888; sp18_trend_and_vol_214291."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "TQQQ", "IEF", "QQQ", "QLD", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "QLD", "GLD", "SPY", "QQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'GLD', 'IEF'], 'params': {'on': 'QQQ', 'n': 168, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 150, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 220}, 'overlays': ['atr_size'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
