"""Backlog idea #372959 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: q 0.95 -> 0.76.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372959
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: q 0.95 -> 0.76."
    source = "Sprint 9 variation of tested idea lap_91f72213ab29_amihud_regime (rule: amihud_regime)"
    symbols = ["QQQ", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 5, 'lookback': 756, 'q': 0.76, 'mode': 'rebound', 'trend': 400, 'freq': 'W', 'fast': 4}
    overlays = ['vol_target']
