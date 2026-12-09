"""Backlog idea #44310 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: XLK -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44310
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: XLK -> TQQQ."
    source = "Sprint 1 variation of tested idea lap_47412a9ba65c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.2, 'exit': 0.84, 'max_hold': 7, 'trend': 0}
    overlays = []
