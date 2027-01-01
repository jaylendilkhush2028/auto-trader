"""Backlog idea #421179 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp16_ibs_reversion_188374; ix351599_trend_and_vol.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 421179
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp16_ibs_reversion_188374; ix351599_trend_and_vol."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "GLD"]
    trade_symbols = ["TQQQ", "SPY", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 48, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 151}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
