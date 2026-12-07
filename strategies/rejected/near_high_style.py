"""Backlog idea #409 (xs_52w_high). Generated from research/backlog.jsonl.

Hold the 3 ETFs closest to their 52-week high, monthly on US style ETFs (value/growth/size).
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 409
    family = "xs_52w_high"
    description = "Hold the 3 ETFs closest to their 52-week high, monthly on US style ETFs (value/growth/size)."
    source = "George & Hwang, 'The 52-Week High and Momentum Investing' (J. Finance 2004) https://doi.org/10.1111/j.1540-6261.2004.00695.x"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY"]
    trade_symbols = []
    params = {}
    overlays = []
