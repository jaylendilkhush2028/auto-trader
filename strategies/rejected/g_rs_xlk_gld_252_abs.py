"""Backlog idea #5917 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of XLK or GLD has the higher 252-day return if positive, else SHY, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5917
    family = "relative_strength_switch"
    description = "Hold whichever of XLK or GLD has the higher 252-day return if positive, else SHY, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["XLK", "GLD", "SHY"]
    trade_symbols = []
    params = {'a': 'XLK', 'b': 'GLD', 'n': 252, 'freq': 'W', 'abs_filter': True}
    overlays = []
