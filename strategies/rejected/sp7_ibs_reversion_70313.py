"""Backlog idea #70313 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 7 (mean_reversion) variation: exit 0.7 -> 0.99; max_hold 10 -> 5; QQQ -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 70313
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 7 (mean_reversion) variation: exit 0.7 -> 0.99; max_hold 10 -> 5; QQQ -> TQQQ."
    source = "Sprint 7 variation of tested idea lap_e6b763a03e68_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.99, 'max_hold': 5, 'trend': 0}
    overlays = []
