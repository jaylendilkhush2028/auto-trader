"""Backlog idea #53521 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | variation: max_hold 15 -> 22; UPRO -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53521
    family = "ibs_reversion"
    description = "ibs_reversion | variation: max_hold 15 -> 22; UPRO -> TQQQ."
    source = "Sprint 1 variation of tested idea lap_e3b60d8c6802_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}
    overlays = []
