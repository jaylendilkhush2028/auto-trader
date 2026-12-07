"""Backlog idea #556 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of SPY or EFA has the higher 21-day return, weekly on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 556
    family = "relative_strength_switch"
    description = "Hold whichever of SPY or EFA has the higher 21-day return, weekly on ."
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["SPY", "EFA"]
    trade_symbols = []
    params = {'a': 'SPY', 'b': 'EFA', 'n': 21, 'freq': 'W'}
    overlays = []
