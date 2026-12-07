"""Backlog idea #212 (xs_low_vol). Generated from research/backlog.jsonl.

Hold the 3 least volatile (63-day) ETFs, monthly on 6 global equity ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 212
    family = "xs_low_vol"
    description = "Hold the 3 least volatile (63-day) ETFs, monthly on 6 global equity ETFs."
    source = "Baker, Bradley & Wurgler, 'Benchmarks as Limits to Arbitrage: the low-volatility anomaly' (FAJ 2011) https://doi.org/10.2469/faj.v67.n1.4"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ"]
    trade_symbols = []
    params = {}
    overlays = []
