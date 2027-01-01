"""Backlog idea #372909 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: + kelly exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372909
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: + kelly exit."
    source = "Sprint 12 variation of tested idea lap_91f72213ab29_amihud_regime (rule: amihud_regime)"
    symbols = ["QQQ", "TQQQ", "TLT", "SHY"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 5, 'lookback': 756, 'q': 0.95, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 2}
    overlays = ['vol_target', 'kelly']
