"""Backlog idea #4817 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of QQQ or GLD has the higher 21-day return, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4817
    family = "relative_strength_switch"
    description = "Hold whichever of QQQ or GLD has the higher 21-day return, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["QQQ", "GLD"]
    trade_symbols = []
    params = {'a': 'QQQ', 'b': 'GLD', 'n': 21, 'freq': 'W', 'abs_filter': False}
    overlays = []
