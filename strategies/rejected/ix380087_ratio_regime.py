"""Backlog idea #380087 (ratio_regime). Generated from research/backlog.jsonl.

ratio_regime | slight adjustment: n 75 -> 60.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 380087
    family = "ratio_regime"
    description = "ratio_regime | slight adjustment: n 75 -> 60."
    source = "Sprint 16 variation of tested idea lap_a0b9f613b9f2_ratio_regime (rule: ratio_regime)"
    symbols = ["XLI", "XLU", "XLK", "GLD", "SHY", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 60, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}
    overlays = []
