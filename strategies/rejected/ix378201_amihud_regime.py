"""Backlog idea #378201 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: lookback 756 -> 945.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378201
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: lookback 756 -> 945."
    source = "Sprint 12 variation of tested idea lap_0bbd956d0424_amihud_regime (rule: amihud_regime)"
    symbols = ["DIA", "SPY", "SHY", "QQQ"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 945, 'q': 0.7, 'mode': 'rebound', 'trend': 100, 'freq': 'W', 'fast': 4}
    overlays = []
