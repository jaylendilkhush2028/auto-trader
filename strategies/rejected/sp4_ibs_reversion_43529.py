"""Backlog idea #44363 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: XLK -> QLD.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44363
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: XLK -> QLD."
    source = "Sprint 1 variation of tested idea lap_36e175d55605_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 0.2, 'exit': 0.84, 'max_hold': 6, 'trend': 0}
    overlays = []
