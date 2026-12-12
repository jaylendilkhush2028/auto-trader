"""Backlog idea #325429 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_sma_tqqq_200_d; sp18_trend_and_vol_214392.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325429
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_sma_tqqq_200_d; sp18_trend_and_vol_214392."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "GLD"]
    trade_symbols = ["TQQQ", "QQQ", "GLD"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 22, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': ['atr_size'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
