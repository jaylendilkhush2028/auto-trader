"""Backlog idea #374675 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: + breakeven exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374675
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: + breakeven exit."
    source = "Sprint 15 variation of tested idea lap_c264615bb319_amihud_regime (rule: amihud_regime)"
    symbols = ["SPY", "TQQQ", "SHY", "QQQ", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 79, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 3}
    overlays = ['breakeven']
