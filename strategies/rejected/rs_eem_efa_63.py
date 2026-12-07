"""Backlog idea #576 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of EEM or EFA has the higher 63-day return, weekly on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 576
    family = "relative_strength_switch"
    description = "Hold whichever of EEM or EFA has the higher 63-day return, weekly on ."
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["EEM", "EFA"]
    trade_symbols = []
    params = {'a': 'EEM', 'b': 'EFA', 'n': 63, 'freq': 'W'}
    overlays = []
