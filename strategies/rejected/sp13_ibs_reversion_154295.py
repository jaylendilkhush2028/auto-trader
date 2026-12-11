"""Backlog idea #155874 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 13 (mean_reversion) variation: QQQ -> TQQQ; max_hold 5 -> 10.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 155874
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 13 (mean_reversion) variation: QQQ -> TQQQ; max_hold 5 -> 10."
    source = "Sprint 13 variation of tested idea lap_ac61c310b2aa_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.14, 'exit': 0.8, 'max_hold': 10, 'trend': 0}
    overlays = []
