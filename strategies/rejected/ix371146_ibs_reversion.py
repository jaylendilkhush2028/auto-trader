"""Backlog idea #371146 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: entry 0.188 -> 0.235.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371146
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: entry 0.188 -> 0.235."
    source = "Sprint 19 variation of tested idea lap_91917ec48324_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'entry': 0.235, 'exit': 0.7, 'max_hold': 10, 'trend': 0}
    overlays = ['crash_vol', 'market_trend']
