"""Backlog idea #53372 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | variation: entry 0.1 -> 0.15.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53372
    family = "ibs_reversion"
    description = "ibs_reversion | variation: entry 0.1 -> 0.15."
    source = "Sprint 1 variation of tested idea lap_e3483b2d520d_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.875, 'max_hold': 7, 'trend': 0}
    overlays = ['kelly']
