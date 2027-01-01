"""Backlog idea #378220 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: entry 0.225 -> 0.135.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378220
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: entry 0.225 -> 0.135."
    source = "Sprint 13 variation of tested idea lap_8eabf9c65775_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'entry': 0.135, 'exit': 0.7, 'max_hold': 20, 'trend': 0}
    overlays = []
