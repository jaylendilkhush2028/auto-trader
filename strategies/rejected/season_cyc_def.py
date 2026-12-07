"""Backlog idea #65 (seasonal_switch). Generated from research/backlog.jsonl.

Hold XLY/XLI/XLB/XLK in months [11, 12, 1, 2, 3, 4], otherwise XLP/XLU/XLV on .
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 65
    family = "seasonal_switch"
    description = "Hold XLY/XLI/XLB/XLK in months [11, 12, 1, 2, 3, 4], otherwise XLP/XLU/XLV on ."
    source = "Bouman & Jacobsen, 'The Halloween Indicator' (AER 2002); Jacobsen & Visaltanachoti (2009) https://doi.org/10.1257/000282802762024683"
    symbols = ["XLY", "XLI", "XLB", "XLK", "XLP", "XLU", "XLV"]
    trade_symbols = []
    params = {'risky': ['XLY', 'XLI', 'XLB', 'XLK'], 'safe': ['XLP', 'XLU', 'XLV'], 'months': [11, 12, 1, 2, 3, 4]}
    overlays = []
