"""Backlog idea #8445 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold whichever of SSO or GLD has the higher 63-day return if positive, else SHY, weekly
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8445
    family = "relative_strength_switch"
    description = "Hold whichever of SSO or GLD has the higher 63-day return if positive, else SHY, weekly"
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["SSO", "GLD", "SHY"]
    trade_symbols = []
    params = {'a': 'SSO', 'b': 'GLD', 'n': 63, 'freq': 'W', 'abs_filter': True}
    overlays = []
