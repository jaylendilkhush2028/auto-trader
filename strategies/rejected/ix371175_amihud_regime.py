"""Backlog idea #371175 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: n 18 -> 22.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371175
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: n 18 -> 22."
    source = "Sprint 9 variation of tested idea lap_630c6a3984f6_amihud_regime (rule: amihud_regime)"
    symbols = ["DIA", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 22, 'lookback': 315, 'q': 0.6, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}
    overlays = []
