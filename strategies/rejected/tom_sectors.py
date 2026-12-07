"""Backlog idea #708 (turn_of_month). Generated from research/backlog.jsonl.

Hold over the last trading day and first 3 days of each month on the 9 SPDR sectors.
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 708
    family = "turn_of_month"
    description = "Hold over the last trading day and first 3 days of each month on the 9 SPDR sectors."
    source = "McConnell & Xu, 'Equity Returns at the Turn of the Month' (FAJ 2008) https://doi.org/10.2469/faj.v64.n2.11"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = []
