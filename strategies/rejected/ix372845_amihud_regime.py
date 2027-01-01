"""Backlog idea #372845 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: fast 5 -> 8; + scale out exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372845
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: fast 5 -> 8; + scale out exit."
    source = "Sprint 18 variation of tested idea lap_721161995c91_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "IEF"]
    trade_symbols = ["SMH", "IEF"]
    params = {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 29, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 8}
    overlays = ['crash_vol', 'scale_out']
