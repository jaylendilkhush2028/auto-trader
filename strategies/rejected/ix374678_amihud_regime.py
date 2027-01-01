"""Backlog idea #374678 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: lookback 252 -> 315; + atr filter exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374678
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: lookback 252 -> 315; + atr filter exit."
    source = "Sprint 22 variation of tested idea lap_2fb6f9e52267_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "UPRO", "TLT", "QQQ", "GLD", "QLD"]
    trade_symbols = ["QLD", "GLD"]
    params = {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 21, 'lookback': 315, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}
    overlays = ['atr_filter']
