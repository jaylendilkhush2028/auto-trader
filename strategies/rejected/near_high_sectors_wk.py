"""Backlog idea #285 (xs_52w_high). Generated from research/backlog.jsonl.

Hold the 3 ETFs closest to their 52-week high, weekly on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 285
    family = "xs_52w_high"
    description = "Hold the 3 ETFs closest to their 52-week high, weekly on the 9 SPDR sectors."
    source = "George & Hwang, 'The 52-Week High and Momentum Investing' (J. Finance 2004) https://doi.org/10.1111/j.1540-6261.2004.00695.x"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {'freq': 'W'}
    overlays = []
