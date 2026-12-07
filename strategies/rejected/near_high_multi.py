"""Backlog idea #126 (xs_52w_high). Generated from research/backlog.jsonl.

Hold the 3 ETFs closest to their 52-week high, monthly on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 126
    family = "xs_52w_high"
    description = "Hold the 3 ETFs closest to their 52-week high, monthly on a 10-ETF multi-asset set."
    source = "George & Hwang, 'The 52-Week High and Momentum Investing' (J. Finance 2004) https://doi.org/10.1111/j.1540-6261.2004.00695.x"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = []
