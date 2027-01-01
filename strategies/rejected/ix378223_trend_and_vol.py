"""Backlog idea #378223 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: long_n default -> 202; + crash vol exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378223
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: long_n default -> 202; + crash vol exit."
    source = "Sprint 18 variation of tested idea lap_1e172471b402_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "SHY", "GLD", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'trend': 210, 'n': 20, 'long_n': 202}
    overlays = ['crash_vol']
