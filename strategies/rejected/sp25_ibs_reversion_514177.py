"""Backlog idea #515921 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: exit 0.7 -> 0.875; max_hold 10 -> 20; max_hold 20 -> 16; entry 0.2 -> 0.1; XLK -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515921
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: exit 0.7 -> 0.875; max_hold 10 -> 20; max_hold 20 -> 16; entry 0.2 -> 0.1; XLK -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_06aaa8a82ea5_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.1, 'exit': 0.875, 'max_hold': 16, 'trend': 0}
    overlays = ['time_exit']
