"""Backlog idea #4379 (xs_52w_high). Generated from research/backlog.jsonl.

Hold the 2 of 18 country ETFs closest to their 52-week high (above the 200-day only)
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4379
    family = "xs_52w_high"
    description = "Hold the 2 of 18 country ETFs closest to their 52-week high (above the 200-day only)"
    source = "George & Hwang, 'The 52-Week High and Momentum Investing' (J. Finance 2004) https://doi.org/10.1111/j.1540-6261.2004.00695.x"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {'top_k': 2, 'freq': 'M', 'trend': 200}
    overlays = []
