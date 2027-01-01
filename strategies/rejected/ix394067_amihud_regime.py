"""Backlog idea #394067 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: q 0.3 -> 0.375.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 394067
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: q 0.3 -> 0.375."
    source = "Sprint 6 variation of tested idea lap_ea3359d0d124_amihud_regime (rule: amihud_regime)"
    symbols = ["SPY", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 44, 'lookback': 252, 'q': 0.375, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 4}
    overlays = []
