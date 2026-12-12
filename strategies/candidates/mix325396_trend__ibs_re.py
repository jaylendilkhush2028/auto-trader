"""Backlog idea #325396 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214305; sp13_ibs_reversion_154269.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325396
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214305; sp13_ibs_reversion_154269."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "TQQQ"]
    trade_symbols = ["SPY", "XLK", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 10, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 755}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
