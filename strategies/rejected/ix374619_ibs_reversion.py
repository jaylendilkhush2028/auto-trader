"""Backlog idea #374619 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market QQQ -> SPY; + atr filter exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374619
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market QQQ -> SPY; + atr filter exit."
    source = "Sprint 22 variation of tested idea lap_48e11619e31c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'entry': 0.2, 'exit': 0.99, 'max_hold': 10, 'trend': 0}
    overlays = ['time_exit', 'atr_filter']
