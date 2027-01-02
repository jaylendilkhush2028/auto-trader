"""Backlog idea #515565 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> TQQQ; exit 0.8 -> 0.56; max_hold 5 -> 2.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515565
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> TQQQ; exit 0.8 -> 0.56; max_hold 5 -> 2."
    source = "Sprint 25 variation of tested idea lap_ac61c310b2aa_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.14, 'exit': 0.56, 'max_hold': 2, 'trend': 0}
    overlays = []
