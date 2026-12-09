"""Backlog idea #54673 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: + time exit exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 54673
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: + time exit exit."
    source = "Sprint 1 variation of tested idea lap_abe4885906b9_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'exit': 0.64}
    overlays = ['time_exit']
