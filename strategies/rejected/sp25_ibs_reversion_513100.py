"""Backlog idea #514844 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: XLK -> TQQQ; entry 0.2 -> 0.14.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 514844
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: XLK -> TQQQ; entry 0.2 -> 0.14."
    source = "Sprint 25 variation of tested idea lap_48e11619e31c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.14, 'exit': 0.8, 'max_hold': 10, 'trend': 0}
    overlays = ['time_exit']
