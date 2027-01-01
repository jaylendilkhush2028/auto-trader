"""Backlog idea #385355 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: fast 6 -> 5; + breakeven exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 385355
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: fast 6 -> 5; + breakeven exit."
    source = "Sprint 15 variation of tested idea lap_ea3359d0d124_amihud_regime (rule: amihud_regime)"
    symbols = ["SPY", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 44, 'lookback': 252, 'q': 0.3, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}
    overlays = ['breakeven']
