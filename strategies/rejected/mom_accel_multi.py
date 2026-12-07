"""Backlog idea #129 (xs_momentum_acceleration). Generated from research/backlog.jsonl.

Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 129
    family = "xs_momentum_acceleration"
    description = "Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly on a 10-ETF multi-asset set."
    source = "Gettleman & Marks, 'Acceleration Strategies' (2006); Chen & Yu momentum acceleration"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = []
