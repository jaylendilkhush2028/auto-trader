"""Backlog idea #378298 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: + market trend exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378298
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: + market trend exit."
    source = "Sprint 15 variation of tested idea lap_721161995c91_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "UPRO"]
    trade_symbols = ["UPRO", "GLD"]
    params = {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.48, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}
    overlays = ['crash_vol', 'market_trend']
