"""Backlog idea #478244 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: + market trend exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 478244
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: + market trend exit."
    source = "Sprint 18 variation of tested idea lap_789b54249d73_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}
    overlays = ['market_trend']
