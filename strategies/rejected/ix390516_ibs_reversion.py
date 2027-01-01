"""Backlog idea #390516 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: entry 0.2 -> 0.16.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 390516
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: entry 0.2 -> 0.16."
    source = "Sprint 7 variation of tested idea lap_48e11619e31c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.8, 'max_hold': 15, 'trend': 0}
    overlays = ['time_exit']
