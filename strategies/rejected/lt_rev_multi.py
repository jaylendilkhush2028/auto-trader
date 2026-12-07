"""Backlog idea #133 (xs_long_term_reversal). Generated from research/backlog.jsonl.

Buy the 3 worst 3-year performers (skip last year), monthly on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 133
    family = "xs_long_term_reversal"
    description = "Buy the 3 worst 3-year performers (skip last year), monthly on a 10-ETF multi-asset set."
    source = "De Bondt & Thaler (1985); Balvers, Wu & Gilliland, country mean reversion (J. Finance 2000) https://doi.org/10.1111/0022-1082.00228"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = []
