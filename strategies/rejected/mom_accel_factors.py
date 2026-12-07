"""Backlog idea #461 (xs_momentum_acceleration). Generated from research/backlog.jsonl.

Hold the top 2 by momentum acceleration (6m return minus prior 6m), monthly on US factor ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 461
    family = "xs_momentum_acceleration"
    description = "Hold the top 2 by momentum acceleration (6m return minus prior 6m), monthly on US factor ETFs."
    source = "Gettleman & Marks, 'Acceleration Strategies' (2006); Chen & Yu momentum acceleration"
    symbols = ["MTUM", "QUAL", "USMV", "VLUE", "SIZE", "SPY"]
    trade_symbols = []
    params = {'top_k': 2}
    overlays = []
