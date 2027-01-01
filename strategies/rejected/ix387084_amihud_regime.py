"""Backlog idea #387084 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: q 0.64 -> 0.8.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 387084
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: q 0.64 -> 0.8."
    source = "Sprint 12 variation of tested idea lap_ae5491e44de1_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "UPRO"]
    trade_symbols = ["UPRO"]
    params = {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 21, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 2}
    overlays = []
