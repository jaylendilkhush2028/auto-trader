"""Backlog idea #372936 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: + chandelier exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372936
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: + chandelier exit."
    source = "Sprint 12 variation of tested idea lap_1d4fe12dc791_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "SHY"]
    trade_symbols = ["SMH", "SHY"]
    params = {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 4, 'lookback': 252, 'q': 0.6, 'mode': 'avoid', 'trend': 50, 'freq': 'W'}
    overlays = ['chandelier']
