"""Backlog idea #70539 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 7 (mean_reversion) variation: QQQ -> TQQQ; exit 0.8 -> 0.99.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 70539
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 7 (mean_reversion) variation: QQQ -> TQQQ; exit 0.8 -> 0.99."
    source = "Sprint 7 variation of tested idea lap_ac61c310b2aa_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.14, 'exit': 0.99, 'max_hold': 5, 'trend': 0}
    overlays = []
