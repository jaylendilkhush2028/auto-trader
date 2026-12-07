"""Backlog idea #421 (opex_week). Generated from research/backlog.jsonl.

Hold only during monthly options-expiration week on SPY/QQQ/IWM/DIA.
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 421
    family = "opex_week"
    description = "Hold only during monthly options-expiration week on SPY/QQQ/IWM/DIA."
    source = "Quantpedia, 'Option-Expiration Week Effect' (Stivers & Sun 2013) https://quantpedia.com/strategies/option-expiration-week-effect"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = []
