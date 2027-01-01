"""Backlog idea #374632 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: exit 0.8 -> 0.64; + kelly exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374632
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: exit 0.8 -> 0.64; + kelly exit."
    source = "Sprint 7 variation of tested idea lap_d685445417a7_ibs_reversion (rule: ibs_reversion)"
    symbols = ["XLK", "SPY"]
    trade_symbols = ["XLK"]
    params = {'entry': 0.3, 'exit': 0.64, 'max_hold': 5, 'trend': 0}
    overlays = ['crash_vol', 'kelly']
