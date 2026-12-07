"""Backlog idea #288 (xs_momentum_acceleration). Generated from research/backlog.jsonl.

Hold the top 3 by momentum acceleration (6m return minus prior 6m), weekly on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 288
    family = "xs_momentum_acceleration"
    description = "Hold the top 3 by momentum acceleration (6m return minus prior 6m), weekly on the 9 SPDR sectors."
    source = "Gettleman & Marks, 'Acceleration Strategies' (2006); Chen & Yu momentum acceleration"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {'freq': 'W'}
    overlays = []
