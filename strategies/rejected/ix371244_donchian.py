"""Backlog idea #371244 (donchian). Generated from research/backlog.jsonl.

donchian | slight adjustment: market SPY -> SSO; entry 80 -> 64.
Why it might work: a nearby setting of a breakouts orb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371244
    family = "donchian"
    description = "donchian | slight adjustment: market SPY -> SSO; entry 80 -> 64."
    source = "Sprint 10 variation of tested idea lap_09c6ff39fda7_donchian (rule: donchian)"
    symbols = ["SSO"]
    trade_symbols = []
    params = {'entry': 64, 'exit': 100}
    overlays = ['market_trend']
