"""Backlog idea #371163 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: + breakeven exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371163
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: + breakeven exit."
    source = "Sprint 22 variation of tested idea lap_906faf389192_amihud_regime (rule: amihud_regime)"
    symbols = ["SPY", "TQQQ", "IEF", "QQQ", "UPRO", "GLD"]
    trade_symbols = ["UPRO", "GLD"]
    params = {'gauge': 'SPY', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 5, 'lookback': 504, 'q': 0.875, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}
    overlays = ['breakeven']
