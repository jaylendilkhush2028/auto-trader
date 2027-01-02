"""Backlog idea #514895 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 10 -> 12; XLK -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 514895
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 10 -> 12; XLK -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_97978dd88d84_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.3, 'exit': 0.35, 'max_hold': 12, 'trend': 0}
    overlays = []
