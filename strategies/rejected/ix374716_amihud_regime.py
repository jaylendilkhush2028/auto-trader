"""Backlog idea #374716 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: trend 200 -> 250.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374716
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: trend 200 -> 250."
    source = "Sprint 9 variation of tested idea lap_91f72213ab29_amihud_regime (rule: amihud_regime)"
    symbols = ["QQQ", "TQQQ", "TLT", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 8, 'lookback': 756, 'q': 0.95, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 2}
    overlays = []
