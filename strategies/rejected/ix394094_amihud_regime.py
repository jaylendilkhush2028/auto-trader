"""Backlog idea #394094 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: lookback 252 -> 403.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 394094
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: lookback 252 -> 403."
    source = "Sprint 18 variation of tested idea lap_789b54249d73_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "SHY", "UPRO"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 34, 'lookback': 403, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 8}
    overlays = []
