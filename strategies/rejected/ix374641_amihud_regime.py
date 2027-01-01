"""Backlog idea #374641 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: fast 3 -> 5.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374641
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: fast 3 -> 5."
    source = "Sprint 9 variation of tested idea lap_e592d5ab2394_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "XLK", "SPY"]
    trade_symbols = ["XLK"]
    params = {'gauge': 'IWM', 'risk_on': 'XLK', 'risk_off': 'cash', 'n': 34, 'lookback': 158, 'q': 0.99, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 5}
    overlays = ['vol_target', 'atr_size']
