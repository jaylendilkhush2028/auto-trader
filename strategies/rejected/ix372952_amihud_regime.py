"""Backlog idea #372952 (amihud_regime). Generated from research/backlog.jsonl.

amihud_regime | slight adjustment: fast 5 -> 6; + chandelier exit.
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372952
    family = "amihud_regime"
    description = "amihud_regime | slight adjustment: fast 5 -> 6; + chandelier exit."
    source = "Sprint 22 variation of tested idea lap_906faf389192_amihud_regime (rule: amihud_regime)"
    symbols = ["SPY", "TQQQ", "IEF", "QQQ", "SMH"]
    trade_symbols = ["SMH", "IEF"]
    params = {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 5, 'lookback': 504, 'q': 0.7, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 6}
    overlays = ['market_trend', 'chandelier']
