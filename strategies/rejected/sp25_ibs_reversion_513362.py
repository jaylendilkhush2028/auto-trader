"""Backlog idea #515106 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> UPRO; max_hold 10 -> 20.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515106
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> UPRO; max_hold 10 -> 20."
    source = "Sprint 25 variation of tested idea lap_483a3b77308e_ibs_reversion (rule: ibs_reversion)"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.8, 'max_hold': 20, 'trend': 0}
    overlays = []
