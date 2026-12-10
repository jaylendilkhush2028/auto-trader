"""Backlog idea #118587 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 10 (mean_reversion) variation: QQQ -> TQQQ; max_hold 10 -> 15; exit 0.7 -> 0.99.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 118587
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 10 (mean_reversion) variation: QQQ -> TQQQ; max_hold 10 -> 15; exit 0.7 -> 0.99."
    source = "Sprint 10 variation of tested idea lap_73d5b0271432_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.18, 'exit': 0.99, 'max_hold': 15, 'trend': 0}
    overlays = []
