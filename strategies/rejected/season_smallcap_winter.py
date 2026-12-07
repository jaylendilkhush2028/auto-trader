"""Backlog idea #553 (seasonal_switch). Generated from research/backlog.jsonl.

Hold IWM/QQQ in months [11, 12, 1], otherwise SPY on .
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 553
    family = "seasonal_switch"
    description = "Hold IWM/QQQ in months [11, 12, 1], otherwise SPY on ."
    source = "Bouman & Jacobsen, 'The Halloween Indicator' (AER 2002); Jacobsen & Visaltanachoti (2009) https://doi.org/10.1257/000282802762024683"
    symbols = ["IWM", "QQQ", "SPY"]
    trade_symbols = []
    params = {'risky': ['IWM', 'QQQ'], 'safe': ['SPY'], 'months': [11, 12, 1]}
    overlays = []
