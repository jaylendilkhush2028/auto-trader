"""Backlog idea #180275 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | sprint 15 (market_illiquidity) variation: IWM -> TQQQ; n 42 -> 29.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 180275
    family = "amihud_regime"
    description = "amihud_regime | sprint 15 (market_illiquidity) variation: IWM -> TQQQ; n 42 -> 29."
    source = "Sprint 15 variation of tested idea lap_5894c47c51e6_amihud_regime (rule: amihud_regime)"
    symbols = ["SPY", "IWM", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 29, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 30, 'freq': 'W', 'fast': 3}
    overlays = []
