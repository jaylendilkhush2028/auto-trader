"""Backlog idea #2658 (xs_52w_high). Generated from research/backlog.jsonl.

Hold the 2 of the 9 sectors plus QQQ and SMH closest to their 52-week high (above the 200-day only)
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2658
    family = "xs_52w_high"
    description = "Hold the 2 of the 9 sectors plus QQQ and SMH closest to their 52-week high (above the 200-day only)"
    source = "George & Hwang, 'The 52-Week High and Momentum Investing' (J. Finance 2004) https://doi.org/10.1111/j.1540-6261.2004.00695.x"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH"]
    trade_symbols = []
    params = {'top_k': 2, 'freq': 'M', 'trend': 200}
    overlays = []
