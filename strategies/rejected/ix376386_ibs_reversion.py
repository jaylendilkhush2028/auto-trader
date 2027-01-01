"""Backlog idea #376386 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: + scale out exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376386
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: + scale out exit."
    source = "Sprint 13 variation of tested idea lap_a47621d0809b_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 0.225, 'exit': 0.35, 'max_hold': 4, 'trend': 0}
    overlays = ['scale_out']
