"""Backlog idea #79441 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: fast 5 -> 3.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 79441
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: fast 5 -> 3."
    source = "Sprint 6 variation of tested idea lap_2fb6f9e52267_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "UPRO", "TLT", "QQQ"]
    trade_symbols = ["UPRO", "TLT"]
    params = {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 315, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 3}
    overlays = []
