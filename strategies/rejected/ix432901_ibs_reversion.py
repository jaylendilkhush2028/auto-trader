"""Backlog idea #432901 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market XLY -> TQQQ; max_hold 8 -> 13.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 432901
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market XLY -> TQQQ; max_hold 8 -> 13."
    source = "Sprint 4 variation of tested idea lap_cb5d924881e2_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.105, 'exit': 0.99, 'max_hold': 13, 'trend': 0}
    overlays = []
