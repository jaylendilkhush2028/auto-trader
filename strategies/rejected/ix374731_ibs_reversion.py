"""Backlog idea #374731 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: exit 0.4 -> 0.5.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374731
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: exit 0.4 -> 0.5."
    source = "Sprint 13 variation of tested idea lap_a6dbef04e9e7_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.75, 'exit': 0.5, 'max_hold': 10, 'trend': 0}
    overlays = []
