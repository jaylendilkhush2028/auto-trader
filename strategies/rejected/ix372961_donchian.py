"""Backlog idea #372961 (donchian). Generated from research/backlog.jsonl.

donchian | slight adjustment: entry 64 -> 102.
Why it might work: a nearby setting of a breakouts orb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372961
    family = "donchian"
    description = "donchian | slight adjustment: entry 64 -> 102."
    source = "Sprint 10 variation of tested idea lap_a30be9228fcb_donchian (rule: donchian)"
    symbols = ["SMH", "SPY"]
    trade_symbols = ["SMH"]
    params = {'entry': 102, 'exit': 125}
    overlays = ['market_trend']
