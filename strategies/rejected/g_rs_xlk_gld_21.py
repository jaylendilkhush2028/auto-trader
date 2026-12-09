"""Backlog idea #5836 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of XLK or GLD has the higher 21-day return, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5836
    family = "relative_strength_switch"
    description = "Hold whichever of XLK or GLD has the higher 21-day return, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["XLK", "GLD"]
    trade_symbols = []
    params = {'a': 'XLK', 'b': 'GLD', 'n': 21, 'freq': 'W', 'abs_filter': False}
    overlays = []
