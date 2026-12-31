"""Backlog idea #365765 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | sprint 22 (market_illiquidity) variation: fast 5 -> 10; SMH -> TQQQ.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 365765
    family = "amihud_regime"
    description = "amihud_regime | sprint 22 (market_illiquidity) variation: fast 5 -> 10; SMH -> TQQQ."
    source = "Sprint 22 variation of tested idea lap_721161995c91_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 10}
    overlays = ['crash_vol']
