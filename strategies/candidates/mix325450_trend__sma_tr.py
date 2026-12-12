"""Backlog idea #325450 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214305; g_sma_qld_200_w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325450
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214305; g_sma_qld_200_w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "QLD"]
    trade_symbols = ["SPY", "XLK", "GLD", "QLD"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 10, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 755}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'sma_trend', 'symbols': ['QLD'], 'params': {'n': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
