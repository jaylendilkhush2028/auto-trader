"""Backlog idea #44508 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: exit 0.64 -> 0.96.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44508
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: exit 0.64 -> 0.96."
    source = "Sprint 1 variation of tested idea lap_c976c8f2868c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ", "SPY"]
    trade_symbols = ["TQQQ"]
    params = {'entry': 0.16, 'exit': 0.96, 'max_hold': 5, 'trend': 0}
    overlays = ['crash_vol']
