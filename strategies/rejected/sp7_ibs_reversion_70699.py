"""Backlog idea #70699 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 7 (mean_reversion) variation: XLK -> TQQQ; entry 0.3 -> 0.15.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 70699
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 7 (mean_reversion) variation: XLK -> TQQQ; entry 0.3 -> 0.15."
    source = "Sprint 7 variation of tested idea lap_d48db256c070_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.64, 'max_hold': 15, 'trend': 0}
    overlays = []
