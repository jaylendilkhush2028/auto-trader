"""Backlog idea #515547 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 8 -> 10; entry 0.2 -> 0.16; XLK -> UPRO.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515547
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 8 -> 10; entry 0.2 -> 0.16; XLK -> UPRO."
    source = "Sprint 25 variation of tested idea lap_ab85e90aacb8_ibs_reversion (rule: ibs_reversion)"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.7, 'max_hold': 10, 'trend': 0}
    overlays = ['breakeven']
