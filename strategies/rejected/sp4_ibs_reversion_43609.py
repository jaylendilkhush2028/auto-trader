"""Backlog idea #44443 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: exit 0.8 -> 0.56; QQQ -> UPRO; max_hold 15 -> 8.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44443
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: exit 0.8 -> 0.56; QQQ -> UPRO; max_hold 15 -> 8."
    source = "Sprint 4 variation of tested idea lap_e3b60d8c6802_ibs_reversion (rule: ibs_reversion)"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'entry': 0.14, 'exit': 0.56, 'max_hold': 8, 'trend': 0}
    overlays = []
