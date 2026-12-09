"""Backlog idea #6235 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of XLK or IWM has the higher 126-day return if positive, else SHY, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6235
    family = "relative_strength_switch"
    description = "Hold whichever of XLK or IWM has the higher 126-day return if positive, else SHY, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["XLK", "IWM", "SHY"]
    trade_symbols = []
    params = {'a': 'XLK', 'b': 'IWM', 'n': 126, 'freq': 'W', 'abs_filter': True}
    overlays = []
