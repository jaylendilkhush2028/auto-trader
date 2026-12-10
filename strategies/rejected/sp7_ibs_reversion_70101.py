"""Backlog idea #70101 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 7 (mean_reversion) variation: exit 0.8 -> 0.56; exit 0.56 -> 0.84; XLK -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 70101
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 7 (mean_reversion) variation: exit 0.8 -> 0.56; exit 0.56 -> 0.84; XLK -> TQQQ."
    source = "Sprint 7 variation of tested idea lap_d685445417a7_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.84, 'max_hold': 5, 'trend': 0}
    overlays = []
