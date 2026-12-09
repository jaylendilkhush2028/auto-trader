"""Backlog idea #3314 (seasonal_switch). Generated from research/backlog.jsonl.

Hold SMH in months [11, 12, 1, 2, 3, 4], otherwise TLT
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3314
    family = "seasonal_switch"
    description = "Hold SMH in months [11, 12, 1, 2, 3, 4], otherwise TLT"
    source = "Bouman & Jacobsen, 'The Halloween Indicator' (AER 2002); Jacobsen & Visaltanachoti (2009) https://doi.org/10.1257/000282802762024683"
    symbols = ["SMH", "TLT"]
    trade_symbols = []
    params = {'risky': ['SMH'], 'safe': ['TLT'], 'months': [11, 12, 1, 2, 3, 4]}
    overlays = []
