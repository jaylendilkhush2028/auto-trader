"""Backlog idea #371157 (donchian). Generated from research/backlog.jsonl.

donchian | slight adjustment: + scale out exit.
Why it might work: a nearby setting of a breakouts orb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371157
    family = "donchian"
    description = "donchian | slight adjustment: + scale out exit."
    source = "Sprint 10 variation of tested idea lap_08e8130223ce_donchian (rule: donchian)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'entry': 35, 'exit': 20}
    overlays = ['scale_out']
