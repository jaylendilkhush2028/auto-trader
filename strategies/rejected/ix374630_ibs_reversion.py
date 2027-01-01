"""Backlog idea #374630 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: max_hold default -> 8.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374630
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: max_hold default -> 8."
    source = "Sprint 1 variation of tested idea lap_f43cc9df0a14_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SMH", "SPY"]
    trade_symbols = ["SMH"]
    params = {'entry': 0.15, 'max_hold': 8}
    overlays = ['crash_vol', 'market_trend']
