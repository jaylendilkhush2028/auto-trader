"""Backlog idea #372983 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: q 0.6 -> 0.75; + atr size exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372983
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: q 0.6 -> 0.75; + atr size exit."
    source = "Sprint 22 variation of tested idea lap_55be154695c8_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD"]
    trade_symbols = ["SMH", "GLD"]
    params = {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 42, 'lookback': 252, 'q': 0.75, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 2}
    overlays = ['vol_target', 'atr_size']
