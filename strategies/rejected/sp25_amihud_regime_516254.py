"""Backlog idea #517998 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | sprint 25 (market_illiquidity) variation: QQQ -> SSO; SSO -> TQQQ.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 517998
    family = "amihud_regime"
    description = "amihud_regime | sprint 25 (market_illiquidity) variation: QQQ -> SSO; SSO -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_2fb6f9e52267_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "UPRO", "TLT", "QQQ", "SSO", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}
    overlays = []
