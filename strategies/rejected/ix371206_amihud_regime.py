"""Backlog idea #371206 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: lookback 126 -> 76.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371206
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: lookback 126 -> 76."
    source = "Sprint 6 variation of tested idea lap_5b8e6db1f2a0_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "UPRO", "GLD", "QLD", "SHY"]
    trade_symbols = ["QLD", "SHY"]
    params = {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 5, 'lookback': 76, 'q': 0.9, 'mode': 'avoid', 'trend': 200, 'freq': 'D'}
    overlays = ['atr_size']
