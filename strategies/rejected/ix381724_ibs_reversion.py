"""Backlog idea #381724 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: + chandelier exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 381724
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: + chandelier exit."
    source = "Sprint 4 variation of tested idea lap_42d828fd49a0_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.8, 'max_hold': 30, 'trend': 0}
    overlays = ['chandelier']
