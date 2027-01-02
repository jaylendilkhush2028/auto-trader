"""Backlog idea #514839 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: XLK -> TQQQ; exit 0.7 -> 0.49.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 514839
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: XLK -> TQQQ; exit 0.7 -> 0.49."
    source = "Sprint 25 variation of tested idea lap_e1ee361691d2_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.49, 'max_hold': 5, 'trend': 0}
    overlays = []
