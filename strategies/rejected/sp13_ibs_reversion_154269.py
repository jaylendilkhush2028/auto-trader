"""Backlog idea #155848 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 13 (mean_reversion) variation: exit 0.7 -> 0.99; XLK -> TQQQ; entry 0.18 -> 0.144.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 155848
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 13 (mean_reversion) variation: exit 0.7 -> 0.99; XLK -> TQQQ; entry 0.18 -> 0.144."
    source = "Sprint 13 variation of tested idea lap_044e6ab6bcb7_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}
    overlays = []
