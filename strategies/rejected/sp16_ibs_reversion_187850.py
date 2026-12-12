"""Backlog idea #189429 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 16 (mean_reversion) variation: exit 0.7 -> 0.875; QQQ -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 189429
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 16 (mean_reversion) variation: exit 0.7 -> 0.875; QQQ -> TQQQ."
    source = "Sprint 16 variation of tested idea lap_a71fc4ef0ce4_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}
    overlays = ['market_trend']
