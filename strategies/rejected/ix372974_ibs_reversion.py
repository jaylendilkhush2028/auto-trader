"""Backlog idea #372974 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market IWM -> SMH; + time exit exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372974
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market IWM -> SMH; + time exit exit."
    source = "Sprint 1 variation of tested idea lap_d685445417a7_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.99, 'max_hold': 5, 'trend': 0}
    overlays = ['time_exit']
