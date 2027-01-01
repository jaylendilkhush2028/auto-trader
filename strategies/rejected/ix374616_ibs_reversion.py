"""Backlog idea #374616 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: + chandelier exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374616
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: + chandelier exit."
    source = "Sprint 16 variation of tested idea lap_42d828fd49a0_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 0.12, 'exit': 0.99, 'max_hold': 15, 'trend': 0}
    overlays = ['chandelier']
