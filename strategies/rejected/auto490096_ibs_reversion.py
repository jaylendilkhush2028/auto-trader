"""Backlog idea #490096 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | variation: max_hold 10 -> 7.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 490096
    family = "ibs_reversion"
    description = "ibs_reversion | variation: max_hold 10 -> 7."
    source = "Sprint 10 variation of tested idea lap_73d5b0271432_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.144, 'exit': 0.875, 'max_hold': 7, 'trend': 0}
    overlays = ['chandelier']
