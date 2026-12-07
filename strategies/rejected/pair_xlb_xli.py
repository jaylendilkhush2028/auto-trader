"""Backlog idea #608 (pairs_reversion). Generated from research/backlog.jsonl.

Pairs trade XLB/XLI: when the 20-day z-score of their price ratio passes 2, long the cheap leg and short the rich one until it reverts on .
Why it might work: two closely related ETFs drift apart on temporary flows and then converge.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 608
    family = "pairs_reversion"
    description = "Pairs trade XLB/XLI: when the 20-day z-score of their price ratio passes 2, long the cheap leg and short the rich one until it reverts on ."
    source = "Gatev, Goetzmann & Rouwenhorst, 'Pairs Trading' (RFS 2006) https://doi.org/10.1093/rfs/hhj020"
    symbols = ["XLB", "XLI"]
    trade_symbols = []
    params = {'a': 'XLB', 'b': 'XLI'}
    overlays = []
