"""Backlog idea #5918 (xs_momentum). Generated from research/backlog.jsonl.

Hold the top 3 of the 9 sectors plus QQQ and SMH by 189-day return (skip 21) if positive, monthly
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5918
    family = "xs_momentum"
    description = "Hold the top 3 of the 9 sectors plus QQQ and SMH by 189-day return (skip 21) if positive, monthly"
    source = "Moskowitz & Grinblatt, 'Do Industries Explain Momentum?' (J. Finance 1999); Faber (2010) https://doi.org/10.1111/0022-1082.00146"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH"]
    trade_symbols = []
    params = {'n': 189, 'skip': 21, 'top_k': 3, 'freq': 'M', 'abs_filter': True}
    overlays = []
