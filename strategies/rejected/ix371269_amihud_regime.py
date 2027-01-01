"""Backlog idea #371269 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: q 0.8 -> 0.48.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371269
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: q 0.8 -> 0.48."
    source = "Sprint 12 variation of tested idea lap_857c529ef438_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SPY", "GLD", "QLD"]
    trade_symbols = ["QLD", "GLD"]
    params = {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 5, 'lookback': 504, 'q': 0.48, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 4}
    overlays = ['market_trend']
