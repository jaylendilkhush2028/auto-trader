"""Backlog idea #6368 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of XLK or QQQ has the higher 126-day return, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6368
    family = "relative_strength_switch"
    description = "Hold whichever of XLK or QQQ has the higher 126-day return, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["XLK", "QQQ"]
    trade_symbols = []
    params = {'a': 'XLK', 'b': 'QQQ', 'n': 126, 'freq': 'W', 'abs_filter': False}
    overlays = []
