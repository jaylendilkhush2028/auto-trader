"""Backlog idea #372916 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: exit 0.4 -> 0.64.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372916
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: exit 0.4 -> 0.64."
    source = "Sprint 1 variation of tested idea lap_36e175d55605_ibs_reversion (rule: ibs_reversion)"
    symbols = ["XLK", "SPY"]
    trade_symbols = ["XLK"]
    params = {'entry': 0.2, 'exit': 0.64, 'max_hold': 6, 'trend': 0}
    overlays = ['crash_vol']
