"""Backlog idea #465 (xs_long_term_reversal). Generated from research/backlog.jsonl.

Buy the 3 worst 3-year performers (skip last year), monthly on US factor ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 465
    family = "xs_long_term_reversal"
    description = "Buy the 3 worst 3-year performers (skip last year), monthly on US factor ETFs."
    source = "De Bondt & Thaler (1985); Balvers, Wu & Gilliland, country mean reversion (J. Finance 2000) https://doi.org/10.1111/0022-1082.00228"
    symbols = ["MTUM", "QUAL", "USMV", "VLUE", "SIZE", "SPY"]
    trade_symbols = []
    params = {'top_k': 2}
    overlays = []
