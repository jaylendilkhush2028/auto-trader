"""Backlog idea #372880 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: exit 0.4 -> 0.32.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372880
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: exit 0.4 -> 0.32."
    source = "Sprint 7 variation of tested idea lap_fe9c347f8ca3_ibs_reversion (rule: ibs_reversion)"
    symbols = ["XLK", "SPY"]
    trade_symbols = ["XLK"]
    params = {'entry': 0.14, 'exit': 0.32, 'max_hold': 15, 'trend': 0}
    overlays = ['market_trend']
