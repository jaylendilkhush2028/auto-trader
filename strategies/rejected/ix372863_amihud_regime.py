"""Backlog idea #372863 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: q 0.7 -> 0.875.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372863
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: q 0.7 -> 0.875."
    source = "Sprint 9 variation of tested idea lap_c8eca79a7d96_amihud_regime (rule: amihud_regime)"
    symbols = ["DIA", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'gauge': 'DIA', 'risk_on': 'SPY', 'risk_off': 'IEF', 'n': 79, 'lookback': 403, 'q': 0.875, 'mode': 'rebound', 'trend': 40, 'freq': 'W', 'fast': 3}
    overlays = []
