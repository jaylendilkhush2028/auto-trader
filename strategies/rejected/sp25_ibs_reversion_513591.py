"""Backlog idea #515335 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: exit 0.8 -> 0.64; exit 0.64 -> 0.448; QQQ -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515335
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: exit 0.8 -> 0.64; exit 0.64 -> 0.448; QQQ -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_eb4323b114b4_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.2, 'exit': 0.448, 'max_hold': 10, 'trend': 0}
    overlays = ['market_trend']
