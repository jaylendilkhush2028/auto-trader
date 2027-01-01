"""Backlog idea #378212 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: + scale out exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378212
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: + scale out exit."
    source = "Sprint 7 variation of tested idea lap_279f33cea8d9_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}
    overlays = ['scale_out']
