"""Backlog idea #378153 (ratio_regime). Generated from research/backlog.jsonl.

ratio_regime | slight adjustment: n 50 -> 62.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378153
    family = "ratio_regime"
    description = "ratio_regime | slight adjustment: n 50 -> 62."
    source = "Sprint 22 variation of tested idea lap_a0b9f613b9f2_ratio_regime (rule: ratio_regime)"
    symbols = ["XLI", "XLU", "XLK", "GLD", "SHY", "UPRO", "IEF"]
    trade_symbols = ["UPRO", "GLD"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 62, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}
    overlays = []
