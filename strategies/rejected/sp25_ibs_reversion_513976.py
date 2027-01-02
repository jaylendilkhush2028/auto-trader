"""Backlog idea #515720 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 10 -> 15; max_hold 15 -> 22; XLK -> QLD.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515720
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 10 -> 15; max_hold 15 -> 22; XLK -> QLD."
    source = "Sprint 25 variation of tested idea lap_61bdc1f831c0_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.8, 'max_hold': 22, 'trend': 0}
    overlays = []
