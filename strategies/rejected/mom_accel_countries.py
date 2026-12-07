"""Backlog idea #106 (xs_momentum_acceleration). Generated from research/backlog.jsonl.

Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on 18 country ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 106
    family = "xs_momentum_acceleration"
    description = "Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on 18 country ETFs."
    source = "Gettleman & Marks, 'Acceleration Strategies' (2006); Chen & Yu momentum acceleration"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = []
