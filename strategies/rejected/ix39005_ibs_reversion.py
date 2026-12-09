"""Backlog idea #39005 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: exit 0.7 -> 0.42.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39005
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: exit 0.7 -> 0.42."
    source = "Sprint 1 variation of tested idea lap_e6b763a03e68_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.42, 'max_hold': 10, 'trend': 0}
    overlays = []
