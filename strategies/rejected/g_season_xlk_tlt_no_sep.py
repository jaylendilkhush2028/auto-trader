"""Backlog idea #2770 (seasonal_switch). Generated from research/backlog.jsonl.

Hold XLK in months [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12], otherwise TLT
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2770
    family = "seasonal_switch"
    description = "Hold XLK in months [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12], otherwise TLT"
    source = "Bouman & Jacobsen, 'The Halloween Indicator' (AER 2002); Jacobsen & Visaltanachoti (2009) https://doi.org/10.1257/000282802762024683"
    symbols = ["XLK", "TLT"]
    trade_symbols = []
    params = {'risky': ['XLK'], 'safe': ['TLT'], 'months': [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]}
    overlays = []
