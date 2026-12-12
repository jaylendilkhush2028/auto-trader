"""Backlog idea #325336 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp18_trend_and_vol_214372; sp16_ibs_reversion_189023.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325336
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp18_trend_and_vol_214372; sp16_ibs_reversion_189023."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "TQQQ"]
    trade_symbols = ["SPY", "QQQ", "SHY", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 158}, 'overlays': ['crash_vol', 'atr_size'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.99}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
