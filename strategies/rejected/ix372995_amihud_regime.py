"""Backlog idea #372995 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: q 0.7 -> 0.42; + atr filter exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372995
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: q 0.7 -> 0.42; + atr filter exit."
    source = "Sprint 18 variation of tested idea lap_8287e567f24d_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "UPRO", "IEF", "XLK"]
    trade_symbols = ["XLK", "IEF"]
    params = {'gauge': 'IWM', 'risk_on': 'XLK', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.42, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 2}
    overlays = ['atr_filter']
