"""Backlog idea #422 (seasonal_switch). Generated from research/backlog.jsonl.

Hold SPY/QQQ/IWM in months [11, 12, 1, 2, 3, 4], otherwise IEF/TLT on .
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 422
    family = "seasonal_switch"
    description = "Hold SPY/QQQ/IWM in months [11, 12, 1, 2, 3, 4], otherwise IEF/TLT on ."
    source = "Bouman & Jacobsen, 'The Halloween Indicator' (AER 2002); Jacobsen & Visaltanachoti (2009) https://doi.org/10.1257/000282802762024683"
    symbols = ["SPY", "QQQ", "IWM", "IEF", "TLT"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'IWM'], 'safe': ['IEF', 'TLT'], 'months': [11, 12, 1, 2, 3, 4]}
    overlays = []
