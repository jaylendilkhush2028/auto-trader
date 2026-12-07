"""Backlog idea #733 (turn_of_month). Generated from research/backlog.jsonl.

Hold over the last trading day and first 3 days of each month on EFA.
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 733
    family = "turn_of_month"
    description = "Hold over the last trading day and first 3 days of each month on EFA."
    source = "McConnell & Xu, 'Equity Returns at the Turn of the Month' (FAJ 2008) https://doi.org/10.2469/faj.v64.n2.11"
    symbols = ["EFA"]
    trade_symbols = []
    params = {}
    overlays = []
