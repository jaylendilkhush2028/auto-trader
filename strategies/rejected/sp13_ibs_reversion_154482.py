"""Backlog idea #156061 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 13 (mean_reversion) variation: XLK -> TQQQ; exit 0.8 -> 0.99.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 156061
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 13 (mean_reversion) variation: XLK -> TQQQ; exit 0.8 -> 0.99."
    source = "Sprint 13 variation of tested idea lap_5754470a6017_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.99, 'max_hold': 5, 'trend': 0}
    overlays = ['time_exit']
