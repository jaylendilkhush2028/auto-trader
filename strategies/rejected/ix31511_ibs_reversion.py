"""Backlog idea #31511 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | common idea: market QQQ -> SMH.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 31511
    family = "ibs_reversion"
    description = "ibs_reversion | common idea: market QQQ -> SMH."
    source = "Sprint 1 variation of tested idea lap_abe4885906b9_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'exit': 0.96}
    overlays = []
