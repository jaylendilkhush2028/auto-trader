"""Backlog idea #18832 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 1 (mean_reversion) variation: XLK -> QLD.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 18832
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 1 (mean_reversion) variation: XLK -> QLD."
    source = "Sprint 1 variation of tested idea lap_d685445417a7_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 0.15, 'exit': 0.8, 'max_hold': 5, 'trend': 0}
    overlays = []
