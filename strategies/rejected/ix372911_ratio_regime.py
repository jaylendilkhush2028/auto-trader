"""Backlog idea #372911 (ratio_regime). Generated from research/backlog.jsonl.

ratio_regime | slight adjustment: + market trend exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372911
    family = "ratio_regime"
    description = "ratio_regime | slight adjustment: + market trend exit."
    source = "Sprint 10 variation of tested idea lap_a0b9f613b9f2_ratio_regime (rule: ratio_regime)"
    symbols = ["XLI", "XLU", "XLK", "GLD", "SHY"]
    trade_symbols = ["XLK", "SHY"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 125, 'risk_on': ['XLK'], 'risk_off': ['SHY']}
    overlays = ['market_trend']
