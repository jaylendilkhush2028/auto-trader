"""Backlog idea #371127 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: + crash vol exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371127
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: + crash vol exit."
    source = "Sprint 1 variation of tested idea lap_73d5b0271432_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'entry': 0.18, 'exit': 0.7, 'max_hold': 5, 'trend': 0}
    overlays = ['market_trend', 'crash_vol']
