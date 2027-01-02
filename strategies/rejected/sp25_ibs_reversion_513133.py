"""Backlog idea #514877 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 10 -> 12; entry 0.25 -> 0.175; XLK -> UPRO.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 514877
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 10 -> 12; entry 0.25 -> 0.175; XLK -> UPRO."
    source = "Sprint 25 variation of tested idea lap_919367cc9234_ibs_reversion (rule: ibs_reversion)"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'entry': 0.175, 'exit': 0.7, 'max_hold': 12, 'trend': 0}
    overlays = []
