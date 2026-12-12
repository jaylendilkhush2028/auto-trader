"""Backlog idea #325422 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214326; sp16_ibs_reversion_188374.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325422
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214326; sp16_ibs_reversion_188374."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "TQQQ"]
    trade_symbols = ["SPY", "QQQ", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 504}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
