"""Backlog idea #57261 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | variation: entry 0.25 -> 0.125; entry 0.125 -> 0.188; max_hold 10 -> 8.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57261
    family = "ibs_reversion"
    description = "ibs_reversion | variation: entry 0.25 -> 0.125; entry 0.125 -> 0.188; max_hold 10 -> 8."
    source = "Sprint 1 variation of tested idea lap_919367cc9234_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.188, 'exit': 0.7, 'max_hold': 8, 'trend': 0}
    overlays = []
