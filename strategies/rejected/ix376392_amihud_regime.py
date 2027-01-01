"""Backlog idea #376392 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: fast 5 -> 6.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376392
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: fast 5 -> 6."
    source = "Sprint 6 variation of tested idea lap_26a1faa54aed_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SPY", "UPRO"]
    trade_symbols = ["UPRO"]
    params = {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 50, 'freq': 'D', 'fast': 6}
    overlays = []
