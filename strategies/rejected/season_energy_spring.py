"""Backlog idea #471 (seasonal_switch). Generated from research/backlog.jsonl.

Hold XLE/XLB in months [2, 3, 4, 5], otherwise XLP/XLU on .
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 471
    family = "seasonal_switch"
    description = "Hold XLE/XLB in months [2, 3, 4, 5], otherwise XLP/XLU on ."
    source = "Bouman & Jacobsen, 'The Halloween Indicator' (AER 2002); Jacobsen & Visaltanachoti (2009) https://doi.org/10.1257/000282802762024683"
    symbols = ["XLE", "XLB", "XLP", "XLU"]
    trade_symbols = []
    params = {'risky': ['XLE', 'XLB'], 'safe': ['XLP', 'XLU'], 'months': [2, 3, 4, 5]}
    overlays = []
