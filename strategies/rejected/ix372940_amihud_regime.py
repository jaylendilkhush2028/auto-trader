"""Backlog idea #372940 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: fast 6 -> 4.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372940
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: fast 6 -> 4."
    source = "Sprint 6 variation of tested idea lap_857c529ef438_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SPY", "GLD"]
    trade_symbols = ["SPY", "GLD"]
    params = {'gauge': 'IWM', 'risk_on': 'SPY', 'risk_off': 'GLD', 'n': 5, 'lookback': 504, 'q': 0.99, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 4}
    overlays = []
