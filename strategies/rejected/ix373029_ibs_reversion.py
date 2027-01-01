"""Backlog idea #373029 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: exit 0.7 -> 0.99.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373029
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: exit 0.7 -> 0.99."
    source = "Sprint 19 variation of tested idea lap_ab85e90aacb8_ibs_reversion (rule: ibs_reversion)"
    symbols = ["XLK", "SPY"]
    trade_symbols = ["XLK"]
    params = {'entry': 0.2, 'exit': 0.99, 'max_hold': 16, 'trend': 0}
    overlays = ['breakeven', 'market_trend']
