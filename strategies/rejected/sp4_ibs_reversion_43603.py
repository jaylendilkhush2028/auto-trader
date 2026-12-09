"""Backlog idea #44437 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: max_hold 5 -> 8; XLK -> SSO.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44437
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: max_hold 5 -> 8; XLK -> SSO."
    source = "Sprint 1 variation of tested idea lap_a47621d0809b_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SSO"]
    trade_symbols = []
    params = {'entry': 0.158, 'exit': 0.875, 'max_hold': 8, 'trend': 0}
    overlays = []
