"""Backlog idea #374660 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market UPRO -> SSO; max_hold 5 -> 8.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374660
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market UPRO -> SSO; max_hold 5 -> 8."
    source = "Sprint 1 variation of tested idea lap_044e6ab6bcb7_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SSO"]
    trade_symbols = []
    params = {'entry': 0.144, 'exit': 0.7, 'max_hold': 8, 'trend': 0}
    overlays = []
