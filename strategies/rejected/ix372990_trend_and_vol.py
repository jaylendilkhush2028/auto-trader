"""Backlog idea #372990 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: trend 80 -> 128.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372990
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: trend 80 -> 128."
    source = "Sprint 12 variation of tested idea lap_123b7201090a_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 128, 'n': 32, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 315}
    overlays = ['atr_size', 'market_trend']
