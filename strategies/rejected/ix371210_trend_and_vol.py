"""Backlog idea #371210 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: n 40 -> 24.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371210
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: n 40 -> 24."
    source = "Sprint 6 variation of tested idea lap_5d2f1c6b97ab_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "TLT", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 24, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'long_n': 315}
    overlays = ['market_trend']
