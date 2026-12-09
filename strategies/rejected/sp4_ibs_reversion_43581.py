"""Backlog idea #44415 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: entry 0.15 -> 0.075; XLK -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44415
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: entry 0.15 -> 0.075; XLK -> TQQQ."
    source = "Sprint 4 variation of tested idea lap_c1ec1337ba3f_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.075, 'exit': 0.7, 'max_hold': 5, 'trend': 0}
    overlays = ['scale_out']
