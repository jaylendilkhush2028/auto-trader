"""Backlog idea #3469 (seasonal_switch). Generated from research/backlog.jsonl.

Hold SMH in months [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12], otherwise SPY
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3469
    family = "seasonal_switch"
    description = "Hold SMH in months [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12], otherwise SPY"
    source = "Bouman & Jacobsen, 'The Halloween Indicator' (AER 2002); Jacobsen & Visaltanachoti (2009) https://doi.org/10.1257/000282802762024683"
    symbols = ["SMH", "SPY"]
    trade_symbols = []
    params = {'risky': ['SMH'], 'safe': ['SPY'], 'months': [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]}
    overlays = []
