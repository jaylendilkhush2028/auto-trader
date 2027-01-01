"""Backlog idea #371104 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: lookback 126 -> 76.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371104
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: lookback 126 -> 76."
    source = "Sprint 15 variation of tested idea lap_720cbf6d2235_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 76, 'q': 0.6, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}
    overlays = ['kelly']
