"""Backlog idea #371126 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market QQQ -> XLV; max_hold 20 -> 25.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371126
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market QQQ -> XLV; max_hold 20 -> 25."
    source = "Sprint 1 variation of tested idea lap_7d57626ce89c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["XLV"]
    trade_symbols = []
    params = {'entry': 0.188, 'exit': 0.7, 'max_hold': 25, 'trend': 0}
    overlays = []
