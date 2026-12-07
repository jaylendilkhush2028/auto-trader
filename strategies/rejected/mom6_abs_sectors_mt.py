"""Backlog idea #575 (xs_momentum). Generated from research/backlog.jsonl.

Hold the top 3 by 6-month return if positive, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 575
    family = "xs_momentum"
    description = "Hold the top 3 by 6-month return if positive, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors."
    source = "Moskowitz & Grinblatt, 'Do Industries Explain Momentum?' (J. Finance 1999); Faber (2010) https://doi.org/10.1111/0022-1082.00146"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'n': 126, 'skip': 0, 'abs_filter': True}
    overlays = ['market_trend']
