"""Backlog idea #221085 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 19 (mean_reversion) variation: XLK -> TQQQ; entry 0.3 -> 0.15.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 221085
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 19 (mean_reversion) variation: XLK -> TQQQ; entry 0.3 -> 0.15."
    source = "Sprint 19 variation of tested idea lap_c1ccc328fa2c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}
    overlays = []
