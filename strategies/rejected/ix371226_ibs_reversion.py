"""Backlog idea #371226 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: exit 0.35 -> 0.21.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371226
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: exit 0.35 -> 0.21."
    source = "Sprint 13 variation of tested idea lap_97978dd88d84_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'entry': 0.3, 'exit': 0.21, 'max_hold': 10, 'trend': 0}
    overlays = ['crash_vol']
