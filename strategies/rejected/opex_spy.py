"""Backlog idea #64 (opex_week). Generated from research/backlog.jsonl.

Hold only during monthly options-expiration week on SPY.
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 64
    family = "opex_week"
    description = "Hold only during monthly options-expiration week on SPY."
    source = "Quantpedia, 'Option-Expiration Week Effect' (Stivers & Sun 2013) https://quantpedia.com/strategies/option-expiration-week-effect"
    symbols = ["SPY"]
    trade_symbols = []
    params = {}
    overlays = []
