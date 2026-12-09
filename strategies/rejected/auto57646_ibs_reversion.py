"""Backlog idea #57646 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | variation: max_hold 5 -> 8.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57646
    family = "ibs_reversion"
    description = "ibs_reversion | variation: max_hold 5 -> 8."
    source = "Sprint 1 variation of tested idea lap_ac61c310b2aa_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 0.175, 'exit': 0.8, 'max_hold': 8, 'trend': 0}
    overlays = []
