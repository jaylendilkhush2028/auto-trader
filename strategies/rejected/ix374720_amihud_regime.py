"""Backlog idea #374720 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: + kelly exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374720
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: + kelly exit."
    source = "Sprint 12 variation of tested idea lap_2fb6f9e52267_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "UPRO", "TLT", "QQQ"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'TLT', 'n': 8, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}
    overlays = ['kelly']
