"""Backlog idea #515310 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 5 -> 4; entry 0.105 -> 0.131; QQQ -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515310
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: max_hold 5 -> 4; entry 0.105 -> 0.131; QQQ -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_cb5d924881e2_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.131, 'exit': 0.99, 'max_hold': 4, 'trend': 0}
    overlays = []
