"""Backlog idea #371191 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market XLK -> IWM; max_hold 5 -> 4.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371191
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market XLK -> IWM; max_hold 5 -> 4."
    source = "Sprint 4 variation of tested idea lap_5d40ce228967_ibs_reversion (rule: ibs_reversion)"
    symbols = ["IWM"]
    trade_symbols = []
    params = {'entry': 0.21, 'exit': 0.28, 'max_hold': 4, 'trend': 0}
    overlays = []
