"""Backlog idea #666 (xs_momentum_acceleration). Generated from research/backlog.jsonl.

Hold the top 2 by momentum acceleration (6m return minus prior 6m), monthly on 6 commodity ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 666
    family = "xs_momentum_acceleration"
    description = "Hold the top 2 by momentum acceleration (6m return minus prior 6m), monthly on 6 commodity ETFs."
    source = "Gettleman & Marks, 'Acceleration Strategies' (2006); Chen & Yu momentum acceleration"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    trade_symbols = []
    params = {'top_k': 2}
    overlays = []
