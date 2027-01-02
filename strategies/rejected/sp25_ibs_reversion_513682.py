"""Backlog idea #515426 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: exit 0.7 -> 0.56; QQQ -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515426
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: exit 0.7 -> 0.56; QQQ -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_7d57626ce89c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.56, 'max_hold': 20, 'trend': 0}
    overlays = []
