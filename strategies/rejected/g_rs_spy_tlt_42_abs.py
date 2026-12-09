"""Backlog idea #2124 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of SPY or TLT has the higher 42-day return if positive, else SHY, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2124
    family = "relative_strength_switch"
    description = "Hold whichever of SPY or TLT has the higher 42-day return if positive, else SHY, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["SPY", "TLT", "SHY"]
    trade_symbols = []
    params = {'a': 'SPY', 'b': 'TLT', 'n': 42, 'freq': 'W', 'abs_filter': True}
    overlays = []
