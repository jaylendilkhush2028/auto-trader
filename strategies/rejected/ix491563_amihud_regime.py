"""Backlog idea #491563 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: fast 5 -> 8; + crash vol exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 491563
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: fast 5 -> 8; + crash vol exit."
    source = "Sprint 9 variation of tested idea lap_eb84d8e1c8d4_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "UPRO"]
    trade_symbols = ["UPRO", "GLD"]
    params = {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 25, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 8}
    overlays = ['crash_vol']
