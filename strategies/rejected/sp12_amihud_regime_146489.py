"""Backlog idea #148068 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | sprint 12 (market_illiquidity) variation: GLD -> TLT; SMH -> TQQQ; lookback 252 -> 202.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 148068
    family = "amihud_regime"
    description = "amihud_regime | sprint 12 (market_illiquidity) variation: GLD -> TLT; SMH -> TQQQ; lookback 252 -> 202."
    source = "Sprint 12 variation of tested idea lap_789b54249d73_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "TLT", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 34, 'lookback': 202, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}
    overlays = []
