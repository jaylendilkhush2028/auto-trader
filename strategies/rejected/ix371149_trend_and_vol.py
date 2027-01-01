"""Backlog idea #371149 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: + breakeven exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371149
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: + breakeven exit."
    source = "Sprint 6 variation of tested idea lap_1e172471b402_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "SHY", "GLD", "XLK"]
    trade_symbols = []
    params = {'on': 'SPY', 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'trend': 300, 'n': 20, 'long_n': 504}
    overlays = ['breakeven']
