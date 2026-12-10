"""Backlog idea #118153 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 10 (mean_reversion) variation: add overlay vol_target; drop overlay vol_target; XLK -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 118153
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 10 (mean_reversion) variation: add overlay vol_target; drop overlay vol_target; XLK -> TQQQ."
    source = "Sprint 10 variation of tested idea lap_c1ccc328fa2c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.3, 'exit': 0.875, 'max_hold': 10, 'trend': 0}
    overlays = []
