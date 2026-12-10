"""Backlog idea #118532 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 10 (mean_reversion) variation: max_hold 5 -> 8; max_hold 8 -> 12; QQQ -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 118532
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 10 (mean_reversion) variation: max_hold 5 -> 8; max_hold 8 -> 12; QQQ -> TQQQ."
    source = "Sprint 10 variation of tested idea lap_cb5d924881e2_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.105, 'exit': 0.99, 'max_hold': 12, 'trend': 0}
    overlays = []
