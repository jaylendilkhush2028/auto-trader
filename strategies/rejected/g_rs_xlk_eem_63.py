"""Backlog idea #6142 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of XLK or EEM has the higher 63-day return, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6142
    family = "relative_strength_switch"
    description = "Hold whichever of XLK or EEM has the higher 63-day return, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["XLK", "EEM"]
    trade_symbols = []
    params = {'a': 'XLK', 'b': 'EEM', 'n': 63, 'freq': 'W', 'abs_filter': False}
    overlays = []
