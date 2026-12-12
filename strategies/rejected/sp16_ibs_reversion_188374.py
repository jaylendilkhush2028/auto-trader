"""Backlog idea #189953 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 16 (mean_reversion) variation: QQQ -> TQQQ; entry 0.15 -> 0.12.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 189953
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 16 (mean_reversion) variation: QQQ -> TQQQ; entry 0.15 -> 0.12."
    source = "Sprint 16 variation of tested idea lap_5799718cab33_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}
    overlays = []
