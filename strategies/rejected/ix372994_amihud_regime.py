"""Backlog idea #372994 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: mode rebound -> avoid; + atr size exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372994
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: mode rebound -> avoid; + atr size exit."
    source = "Sprint 6 variation of tested idea lap_e8d8fc0474c2_amihud_regime (rule: amihud_regime)"
    symbols = ["QQQ", "TQQQ", "TLT", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 5, 'lookback': 756, 'q': 0.475, 'mode': 'avoid', 'trend': 200, 'freq': 'W', 'fast': 2}
    overlays = ['vol_target', 'atr_size']
