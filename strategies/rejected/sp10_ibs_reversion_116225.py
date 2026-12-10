"""Backlog idea #117997 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 10 (mean_reversion) variation: entry 0.2 -> 0.14; QQQ -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 117997
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 10 (mean_reversion) variation: entry 0.2 -> 0.14; QQQ -> TQQQ."
    source = "Sprint 10 variation of tested idea lap_eb4323b114b4_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.14, 'exit': 0.8, 'max_hold': 10, 'trend': 0}
    overlays = ['market_trend']
