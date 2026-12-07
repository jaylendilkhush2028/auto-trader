"""Backlog idea #168 (relative_strength_switch). Generated from research/backlog.jsonl.

Hold the stronger of HYG/IEF over 63 days only if its return is positive, else SHY on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 168
    family = "relative_strength_switch"
    description = "Hold the stronger of HYG/IEF over 63 days only if its return is positive, else SHY on ."
    source = "Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum https://www.optimalmomentum.com/"
    symbols = ["HYG", "IEF", "SHY"]
    trade_symbols = []
    params = {'a': 'HYG', 'b': 'IEF', 'n': 63, 'freq': 'W', 'abs_filter': True}
    overlays = []
