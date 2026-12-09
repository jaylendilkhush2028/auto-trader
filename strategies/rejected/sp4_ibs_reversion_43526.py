"""Backlog idea #44360 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: QQQ -> TQQQ; TQQQ -> SMH; exit 0.99 -> 0.693.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44360
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: QQQ -> TQQQ; TQQQ -> SMH; exit 0.99 -> 0.693."
    source = "Sprint 4 variation of tested idea lap_cb5d924881e2_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'entry': 0.105, 'exit': 0.693, 'max_hold': 5, 'trend': 0}
    overlays = []
