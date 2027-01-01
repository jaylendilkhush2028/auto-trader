"""Backlog idea #372844 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: trend 180 -> 225; + atr filter exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372844
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: trend 180 -> 225; + atr filter exit."
    source = "Sprint 21 variation of tested idea lap_81e4a6033182_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "XLK"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 225, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['GLD']}
    overlays = ['atr_size', 'atr_filter']
