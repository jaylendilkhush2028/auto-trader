"""Backlog idea #372941 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: entry 0.24 -> 0.144; + breakeven exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372941
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: entry 0.24 -> 0.144; + breakeven exit."
    source = "Sprint 1 variation of tested idea lap_d48db256c070_ibs_reversion (rule: ibs_reversion)"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'entry': 0.144, 'exit': 0.64, 'max_hold': 15, 'trend': 0}
    overlays = ['vol_target', 'breakeven']
