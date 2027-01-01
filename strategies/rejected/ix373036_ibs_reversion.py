"""Backlog idea #373036 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: max_hold 2 -> 1.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373036
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: max_hold 2 -> 1."
    source = "Sprint 1 variation of tested idea lap_cb5d924881e2_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'entry': 0.105, 'exit': 0.99, 'max_hold': 1, 'trend': 0}
    overlays = ['market_trend']
