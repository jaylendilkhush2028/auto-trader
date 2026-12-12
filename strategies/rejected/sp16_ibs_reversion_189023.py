"""Backlog idea #190602 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 16 (mean_reversion) variation: QQQ -> UPRO; UPRO -> TQQQ; exit 0.8 -> 0.99; drop overlay crash_vol; add overlay vol_target; drop overlay vol_target.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 190602
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 16 (mean_reversion) variation: QQQ -> UPRO; UPRO -> TQQQ; exit 0.8 -> 0.99; drop overlay crash_vol; add overlay vol_target; drop overlay vol_target."
    source = "Sprint 16 variation of tested idea lap_f43cc9df0a14_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.99}
    overlays = []
