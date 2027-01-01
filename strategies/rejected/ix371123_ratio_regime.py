"""Backlog idea #371123 (ratio_regime). Generated from research/backlog.jsonl.

ratio_regime | slight adjustment: n 75 -> 120; + scale out exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371123
    family = "ratio_regime"
    description = "ratio_regime | slight adjustment: n 75 -> 120; + scale out exit."
    source = "Sprint 7 variation of tested idea lap_de3bcac140ca_ratio_regime (rule: ratio_regime)"
    symbols = ["XLI", "XLU", "QQQ", "SHY", "XLK", "SSO"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 120, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}
    overlays = ['scale_out']
