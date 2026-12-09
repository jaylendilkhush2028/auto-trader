"""Backlog idea #44536 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: XLK -> TQQQ; max_hold 5 -> 4.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44536
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: XLK -> TQQQ; max_hold 5 -> 4."
    source = "Sprint 4 variation of tested idea lap_5754470a6017_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.8, 'max_hold': 4, 'trend': 0}
    overlays = ['time_exit']
