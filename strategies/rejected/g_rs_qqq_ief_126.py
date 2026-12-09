"""Backlog idea #4757 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of QQQ or IEF has the higher 126-day return, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4757
    family = "relative_strength_switch"
    description = "Hold whichever of QQQ or IEF has the higher 126-day return, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["QQQ", "IEF"]
    trade_symbols = []
    params = {'a': 'QQQ', 'b': 'IEF', 'n': 126, 'freq': 'W', 'abs_filter': False}
    overlays = []
