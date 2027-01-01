"""Backlog idea #371253 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: + kelly exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371253
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: + kelly exit."
    source = "Sprint 9 variation of tested idea lap_a81fa760f06c_amihud_regime (rule: amihud_regime)"
    symbols = ["SPY", "QLD", "GLD", "SMH"]
    trade_symbols = ["SMH", "GLD"]
    params = {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 21, 'lookback': 101, 'q': 0.68, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 4}
    overlays = ['atr_size', 'kelly']
