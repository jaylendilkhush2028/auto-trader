"""Backlog idea #372854 (ratio_regime). Generated from research/backlog.jsonl.

ratio_regime | slight adjustment: n 70 -> 42; + vol target exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372854
    family = "ratio_regime"
    description = "ratio_regime | slight adjustment: n 70 -> 42; + vol target exit."
    source = "Sprint 10 variation of tested idea lap_7b5dcf3a523b_ratio_regime (rule: ratio_regime)"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "TLT", "TQQQ", "XLY"]
    trade_symbols = ["XLY", "TLT"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 42, 'risk_on': ['XLY'], 'risk_off': ['TLT']}
    overlays = ['kelly', 'market_trend', 'vol_target']
