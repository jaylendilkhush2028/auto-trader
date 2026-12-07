"""Backlog idea #235 (month_end_rebalance_flow). Generated from research/backlog.jsonl.

Pension rebalancing flows: over the last 3 sessions of each month hold whichever of SPY/TLT is behind month-to-date on .
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 235
    family = "month_end_rebalance_flow"
    description = "Pension rebalancing flows: over the last 3 sessions of each month hold whichever of SPY/TLT is behind month-to-date on ."
    source = "Harvey, Mazzoleni & Melone, 'The Unintended Consequences of Rebalancing' (NBER 2025) https://www.nber.org/papers/w33554"
    symbols = ["SPY", "TLT"]
    trade_symbols = []
    params = {'equity': 'SPY', 'bond': 'TLT', 'days': 3}
    overlays = []
