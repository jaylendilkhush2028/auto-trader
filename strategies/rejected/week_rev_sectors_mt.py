"""Backlog idea #291 (xs_reversal). Generated from research/backlog.jsonl.

Buy the 2 worst performers of the past week, rebalance weekly (only while SPY is above its 200-day) on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 291
    family = "xs_reversal"
    description = "Buy the 2 worst performers of the past week, rebalance weekly (only while SPY is above its 200-day) on the 9 SPDR sectors."
    source = "Lehmann, 'Fads, Martingales, and Market Efficiency' (QJE 1990): weekly reversal https://doi.org/10.2307/2937816"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {}
    overlays = ['market_trend']
