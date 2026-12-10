"""Backlog idea #117731 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 10 (mean_reversion) variation: entry 0.18 -> 0.144; QQQ -> TQQQ; exit 0.7 -> 0.875.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 117731
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 10 (mean_reversion) variation: entry 0.18 -> 0.144; QQQ -> TQQQ; exit 0.7 -> 0.875."
    source = "Sprint 10 variation of tested idea lap_73d5b0271432_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}
    overlays = []
