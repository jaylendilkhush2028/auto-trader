"""Backlog idea #515769 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: XLK -> TQQQ; max_hold 5 -> 6.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515769
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: XLK -> TQQQ; max_hold 5 -> 6."
    source = "Sprint 25 variation of tested idea lap_279f33cea8d9_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.12, 'exit': 0.8, 'max_hold': 6, 'trend': 0}
    overlays = []
