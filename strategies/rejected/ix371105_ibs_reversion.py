"""Backlog idea #371105 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market QQQ -> XLP; + scale out exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371105
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market QQQ -> XLP; + scale out exit."
    source = "Sprint 1 variation of tested idea lap_73634e4bf510_ibs_reversion (rule: ibs_reversion)"
    symbols = ["XLP"]
    trade_symbols = []
    params = {'exit': 0.8, 'max_hold': 8}
    overlays = ['crash_vol', 'scale_out']
