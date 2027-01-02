"""Backlog idea #514957 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: XLK -> UPRO; max_hold 5 -> 10.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 514957
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: XLK -> UPRO; max_hold 5 -> 10."
    source = "Sprint 25 variation of tested idea lap_5754470a6017_ibs_reversion (rule: ibs_reversion)"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.8, 'max_hold': 10, 'trend': 0}
    overlays = ['time_exit']
