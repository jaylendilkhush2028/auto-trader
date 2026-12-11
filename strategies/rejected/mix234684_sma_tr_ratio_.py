"""Backlog idea #234684 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_sma_tqqq_250_w; g_ratio_xhb_spy_200_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234684
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_sma_tqqq_250_w; g_ratio_xhb_spy_200_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XHB", "SPY", "QLD", "IEF"]
    trade_symbols = ["TQQQ", "QLD", "IEF"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
