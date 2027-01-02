"""Backlog idea #515417 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> TQQQ; max_hold 5 -> 8.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515417
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> TQQQ; max_hold 5 -> 8."
    source = "Sprint 25 variation of tested idea lap_2211a443d457_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.2, 'exit': 0.7, 'max_hold': 8, 'trend': 0}
    overlays = ['crash_vol']
