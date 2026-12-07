"""Backlog idea #701 (xs_momentum_acceleration). Generated from research/backlog.jsonl.

Hold the top 2 by momentum acceleration (6m return minus prior 6m), monthly on Faber's 5 asset classes.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 701
    family = "xs_momentum_acceleration"
    description = "Hold the top 2 by momentum acceleration (6m return minus prior 6m), monthly on Faber's 5 asset classes."
    source = "Gettleman & Marks, 'Acceleration Strategies' (2006); Chen & Yu momentum acceleration"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC"]
    trade_symbols = []
    params = {'top_k': 2}
    overlays = []
