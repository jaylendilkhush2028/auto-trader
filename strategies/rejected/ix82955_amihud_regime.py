"""Backlog idea #82955 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: + atr filter exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 82955
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: + atr filter exit."
    source = "Sprint 6 variation of tested idea lap_906faf389192_amihud_regime (rule: amihud_regime)"
    symbols = ["SPY", "TQQQ", "IEF", "QQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 5, 'lookback': 353, 'q': 0.7, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}
    overlays = ['atr_filter']
