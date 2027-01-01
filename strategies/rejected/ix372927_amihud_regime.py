"""Backlog idea #372927 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: q 0.75 -> 0.99.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372927
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: q 0.75 -> 0.99."
    source = "Sprint 6 variation of tested idea lap_e48c6aae4407_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "TQQQ", "SPY"]
    trade_symbols = ["TQQQ"]
    params = {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 504, 'q': 0.99, 'mode': 'avoid', 'trend': 0, 'freq': 'W', 'fast': 2}
    overlays = ['atr_size', 'market_trend', 'crash_vol']
