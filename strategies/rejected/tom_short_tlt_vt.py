"""Backlog idea #771 (turn_of_month). Generated from research/backlog.jsonl.

Short turn-of-month window: last day + first 2 days (positions sized to 10% target volatility) on TLT.
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 771
    family = "turn_of_month"
    description = "Short turn-of-month window: last day + first 2 days (positions sized to 10% target volatility) on TLT."
    source = "McConnell & Xu, 'Equity Returns at the Turn of the Month' (FAJ 2008) https://doi.org/10.2469/faj.v64.n2.11"
    symbols = ["TLT"]
    trade_symbols = []
    params = {'before': 1, 'after': 2}
    overlays = ['vol_target']
