"""Backlog idea #6298 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of XLK or SPY has the higher 126-day return, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6298
    family = "relative_strength_switch"
    description = "Hold whichever of XLK or SPY has the higher 126-day return, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["XLK", "SPY"]
    trade_symbols = []
    params = {'a': 'XLK', 'b': 'SPY', 'n': 126, 'freq': 'W', 'abs_filter': False}
    overlays = []
