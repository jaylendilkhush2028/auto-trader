"""Backlog idea #274 (turn_of_month). Generated from research/backlog.jsonl.

Hold over the last trading day and first 3 days of each month on 18 country ETFs.
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 274
    family = "turn_of_month"
    description = "Hold over the last trading day and first 3 days of each month on 18 country ETFs."
    source = "McConnell & Xu, 'Equity Returns at the Turn of the Month' (FAJ 2008) https://doi.org/10.2469/faj.v64.n2.11"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = []
