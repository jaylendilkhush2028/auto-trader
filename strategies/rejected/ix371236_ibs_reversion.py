"""Backlog idea #371236 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: max_hold 5 -> 3; + market trend exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371236
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: max_hold 5 -> 3; + market trend exit."
    source = "Sprint 13 variation of tested idea lap_ebbb26d1efaf_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.875, 'max_hold': 3, 'trend': 0}
    overlays = ['vol_target', 'market_trend']
