"""Backlog idea #364661 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 22 (mean_reversion) variation: entry 0.15 -> 0.188; QQQ -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 364661
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 22 (mean_reversion) variation: entry 0.15 -> 0.188; QQQ -> TQQQ."
    source = "Sprint 22 variation of tested idea lap_f43cc9df0a14_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.188}
    overlays = ['crash_vol']
