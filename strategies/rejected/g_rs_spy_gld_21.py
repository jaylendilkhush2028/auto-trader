"""Backlog idea #2749 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of SPY or GLD has the higher 21-day return, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2749
    family = "relative_strength_switch"
    description = "Hold whichever of SPY or GLD has the higher 21-day return, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["SPY", "GLD"]
    trade_symbols = []
    params = {'a': 'SPY', 'b': 'GLD', 'n': 21, 'freq': 'W', 'abs_filter': False}
    overlays = []
