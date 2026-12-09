"""Backlog idea #31509 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | common idea: market QQQ -> XLK.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 31509
    family = "ibs_reversion"
    description = "ibs_reversion | common idea: market QQQ -> XLK."
    source = "Sprint 1 variation of tested idea lap_abe4885906b9_ibs_reversion (rule: ibs_reversion)"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'exit': 0.96}
    overlays = []
