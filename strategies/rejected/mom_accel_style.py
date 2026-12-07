"""Backlog idea #412 (xs_momentum_acceleration). Generated from research/backlog.jsonl.

Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on US style ETFs (value/growth/size).
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 412
    family = "xs_momentum_acceleration"
    description = "Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on US style ETFs (value/growth/size)."
    source = "Gettleman & Marks, 'Acceleration Strategies' (2006); Chen & Yu momentum acceleration"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY"]
    trade_symbols = []
    params = {}
    overlays = []
