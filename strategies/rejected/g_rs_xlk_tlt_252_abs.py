"""Backlog idea #5716 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of XLK or TLT has the higher 252-day return if positive, else SHY, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5716
    family = "relative_strength_switch"
    description = "Hold whichever of XLK or TLT has the higher 252-day return if positive, else SHY, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["XLK", "TLT", "SHY"]
    trade_symbols = []
    params = {'a': 'XLK', 'b': 'TLT', 'n': 252, 'freq': 'W', 'abs_filter': True}
    overlays = []
