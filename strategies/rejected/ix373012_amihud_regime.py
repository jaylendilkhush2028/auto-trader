"""Backlog idea #373012 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: lookback 504 -> 403.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373012
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: lookback 504 -> 403."
    source = "Sprint 6 variation of tested idea lap_857c529ef438_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SPY", "GLD", "TLT"]
    trade_symbols = ["SPY", "TLT"]
    params = {'gauge': 'IWM', 'risk_on': 'SPY', 'risk_off': 'TLT', 'n': 5, 'lookback': 403, 'q': 0.8, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 4}
    overlays = []
