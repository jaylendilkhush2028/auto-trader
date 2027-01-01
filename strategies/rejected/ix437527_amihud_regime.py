"""Backlog idea #437527 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: trend 15 -> 19.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 437527
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: trend 15 -> 19."
    source = "Sprint 9 variation of tested idea lap_5894c47c51e6_amihud_regime (rule: amihud_regime)"
    symbols = ["SPY", "IWM", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 19, 'freq': 'W', 'fast': 3}
    overlays = ['crash_vol']
