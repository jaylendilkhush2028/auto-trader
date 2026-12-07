"""Backlog idea #292 (xs_long_term_reversal). Generated from research/backlog.jsonl.

Buy the 3 worst 3-year performers (skip last year), monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 292
    family = "xs_long_term_reversal"
    description = "Buy the 3 worst 3-year performers (skip last year), monthly (only while SPY is above its 200-day) on the 9 SPDR sectors."
    source = "De Bondt & Thaler (1985); Balvers, Wu & Gilliland, country mean reversion (J. Finance 2000) https://doi.org/10.1111/0022-1082.00228"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {}
    overlays = ['market_trend']
