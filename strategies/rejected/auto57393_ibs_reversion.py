"""Backlog idea #57393 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | variation: entry 0.14 -> 0.28; exit 0.8 -> 0.64.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57393
    family = "ibs_reversion"
    description = "ibs_reversion | variation: entry 0.14 -> 0.28; exit 0.8 -> 0.64."
    source = "Sprint 1 variation of tested idea lap_e3b60d8c6802_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.28, 'exit': 0.64, 'max_hold': 12, 'trend': 0}
    overlays = []
