"""Backlog idea #57390 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | variation: max_hold 5 -> 10; max_hold 10 -> 7; entry 0.2 -> 0.1.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57390
    family = "ibs_reversion"
    description = "ibs_reversion | variation: max_hold 5 -> 10; max_hold 10 -> 7; entry 0.2 -> 0.1."
    source = "Sprint 1 variation of tested idea lap_03cab4185965_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.1, 'exit': 0.99, 'max_hold': 7, 'trend': 0}
    overlays = ['market_trend']
