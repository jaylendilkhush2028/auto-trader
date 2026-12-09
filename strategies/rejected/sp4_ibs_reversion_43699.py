"""Backlog idea #44533 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: QQQ -> UPRO.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44533
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: QQQ -> UPRO."
    source = "Sprint 4 variation of tested idea lap_42d828fd49a0_ibs_reversion (rule: ibs_reversion)"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.8, 'max_hold': 15, 'trend': 0}
    overlays = []
