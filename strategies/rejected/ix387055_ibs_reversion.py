"""Backlog idea #387055 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: exit 0.96 -> 0.768.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 387055
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: exit 0.96 -> 0.768."
    source = "Sprint 7 variation of tested idea lap_d48db256c070_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'entry': 0.3, 'exit': 0.768, 'max_hold': 15, 'trend': 0}
    overlays = []
