"""Backlog idea #371201 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: max_hold 12 -> 10; + atr size exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371201
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: max_hold 12 -> 10; + atr size exit."
    source = "Sprint 1 variation of tested idea lap_40e8cd20df94_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}
    overlays = ['atr_size']
