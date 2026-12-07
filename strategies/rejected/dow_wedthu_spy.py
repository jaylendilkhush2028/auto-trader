"""Backlog idea #836 (day_of_week). Generated from research/backlog.jsonl.

Hold SPY only on wedthu sessions on SPY.
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 836
    family = "day_of_week"
    description = "Hold SPY only on wedthu sessions on SPY."
    source = "French, 'Stock Returns and the Weekend Effect' (JFE 1980) https://doi.org/10.1016/0304-405X(80)90021-5"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'days': [2, 3]}
    overlays = []
