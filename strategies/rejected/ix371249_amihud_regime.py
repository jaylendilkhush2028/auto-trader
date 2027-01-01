"""Backlog idea #371249 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: lookback 126 -> 202.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371249
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: lookback 126 -> 202."
    source = "Sprint 6 variation of tested idea lap_7072e41a6007_amihud_regime (rule: amihud_regime)"
    symbols = ["SPY", "QLD", "GLD", "SHY", "XLY", "TLT"]
    trade_symbols = ["XLY", "TLT"]
    params = {'gauge': 'SPY', 'risk_on': 'XLY', 'risk_off': 'TLT', 'n': 21, 'lookback': 202, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 2}
    overlays = ['atr_size']
