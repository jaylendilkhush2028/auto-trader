"""Backlog idea #58804 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: entry 0.15 -> 0.12; + scale out exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 58804
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: entry 0.15 -> 0.12; + scale out exit."
    source = "Sprint 4 variation of tested idea lap_42d828fd49a0_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.12, 'exit': 0.8, 'max_hold': 15, 'trend': 0}
    overlays = ['scale_out']
