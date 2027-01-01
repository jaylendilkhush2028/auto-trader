"""Backlog idea #374736 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market XLK -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374736
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market XLK -> TQQQ."
    source = "Sprint 7 variation of tested idea lap_5d40ce228967_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.294, 'exit': 0.4, 'max_hold': 5, 'trend': 0}
    overlays = []
