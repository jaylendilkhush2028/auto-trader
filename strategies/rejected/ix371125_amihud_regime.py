"""Backlog idea #371125 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: n 29 -> 46; + chandelier exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371125
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: n 29 -> 46; + chandelier exit."
    source = "Sprint 22 variation of tested idea lap_35c7de47d434_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "SHY", "IEF"]
    trade_symbols = ["SMH", "IEF"]
    params = {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 46, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}
    overlays = ['scale_out', 'chandelier']
