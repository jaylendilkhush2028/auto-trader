"""Backlog idea #371147 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: fast 5 -> 4.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371147
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: fast 5 -> 4."
    source = "Sprint 9 variation of tested idea lap_35c7de47d434_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "TLT"]
    trade_symbols = ["SMH", "TLT"]
    params = {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 4}
    overlays = ['scale_out']
