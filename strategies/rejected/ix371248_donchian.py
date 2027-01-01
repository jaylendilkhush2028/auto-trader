"""Backlog idea #371248 (donchian). Generated from research/backlog.jsonl.

donchian | slight adjustment: market QQQ -> XLK; entry 100 -> 60; + atr filter exit.
Why it might work: a nearby setting of a breakouts orb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371248
    family = "donchian"
    description = "donchian | slight adjustment: market QQQ -> XLK; entry 100 -> 60; + atr filter exit."
    source = "Sprint 19 variation of tested idea lap_08e8130223ce_donchian (rule: donchian)"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'entry': 60, 'exit': 60}
    overlays = ['atr_filter']
