"""Backlog idea #107419 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | sprint 9 (market_illiquidity) variation: drop overlay vol_target; GLD -> TLT; SMH -> TQQQ.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 107419
    family = "amihud_regime"
    description = "amihud_regime | sprint 9 (market_illiquidity) variation: drop overlay vol_target; GLD -> TLT; SMH -> TQQQ."
    source = "Sprint 9 variation of tested idea lap_eb84d8e1c8d4_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "TLT", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 25, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}
    overlays = []
