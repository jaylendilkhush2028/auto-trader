"""Backlog idea #514875 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: entry 0.2 -> 0.16; QQQ -> QLD.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 514875
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: entry 0.2 -> 0.16; QQQ -> QLD."
    source = "Sprint 25 variation of tested idea lap_c61fce6b2d35_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.8, 'max_hold': 5, 'trend': 0}
    overlays = ['scale_out']
