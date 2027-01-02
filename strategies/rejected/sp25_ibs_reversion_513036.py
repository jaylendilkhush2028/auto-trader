"""Backlog idea #514780 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> UPRO; max_hold 5 -> 6.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 514780
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> UPRO; max_hold 5 -> 6."
    source = "Sprint 25 variation of tested idea lap_73634e4bf510_ibs_reversion (rule: ibs_reversion)"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'exit': 0.8, 'max_hold': 6}
    overlays = ['crash_vol']
