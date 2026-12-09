"""Backlog idea #4023 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of SPY or IWM has the higher 42-day return, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4023
    family = "relative_strength_switch"
    description = "Hold whichever of SPY or IWM has the higher 42-day return, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["SPY", "IWM"]
    trade_symbols = []
    params = {'a': 'SPY', 'b': 'IWM', 'n': 42, 'freq': 'W', 'abs_filter': False}
    overlays = []
