"""Backlog idea #70696 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 7 (mean_reversion) variation: exit 0.7 -> 0.875; XLK -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 70696
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 7 (mean_reversion) variation: exit 0.7 -> 0.875; XLK -> TQQQ."
    source = "Sprint 7 variation of tested idea lap_919367cc9234_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.25, 'exit': 0.875, 'max_hold': 10, 'trend': 0}
    overlays = []
