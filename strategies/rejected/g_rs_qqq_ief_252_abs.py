"""Backlog idea #4802 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of QQQ or IEF has the higher 252-day return if positive, else SHY, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4802
    family = "relative_strength_switch"
    description = "Hold whichever of QQQ or IEF has the higher 252-day return if positive, else SHY, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["QQQ", "IEF", "SHY"]
    trade_symbols = []
    params = {'a': 'QQQ', 'b': 'IEF', 'n': 252, 'freq': 'W', 'abs_filter': True}
    overlays = []
