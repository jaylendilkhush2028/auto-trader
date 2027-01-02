"""Backlog idea #515722 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 5 -> 6; exit 0.8 -> 0.64; QQQ -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515722
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 5 -> 6; exit 0.8 -> 0.64; QQQ -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_73634e4bf510_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'exit': 0.64, 'max_hold': 6}
    overlays = ['crash_vol']
