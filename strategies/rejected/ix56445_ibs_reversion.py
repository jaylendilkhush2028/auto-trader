"""Backlog idea #56445 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: max_hold 4 -> 6; + scale out exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 56445
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: max_hold 4 -> 6; + scale out exit."
    source = "Sprint 4 variation of tested idea lap_5754470a6017_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.8, 'max_hold': 6, 'trend': 0}
    overlays = ['time_exit', 'scale_out']
