"""Backlog idea #372851 (ratio_regime). Generated from research/backlog.jsonl.

ratio_regime | slight adjustment: + scale out exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372851
    family = "ratio_regime"
    description = "ratio_regime | slight adjustment: + scale out exit."
    source = "Sprint 10 variation of tested idea lap_7b5dcf3a523b_ratio_regime (rule: ratio_regime)"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "TLT", "SMH"]
    trade_symbols = ["SMH", "TLT"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SMH'], 'risk_off': ['TLT']}
    overlays = ['kelly', 'scale_out']
