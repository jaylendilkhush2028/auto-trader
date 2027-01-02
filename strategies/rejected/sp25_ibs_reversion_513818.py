"""Backlog idea #515562 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> TQQQ; entry 0.2 -> 0.16.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515562
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> TQQQ; entry 0.2 -> 0.16."
    source = "Sprint 25 variation of tested idea lap_2211a443d457_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.7, 'max_hold': 5, 'trend': 0}
    overlays = ['crash_vol']
