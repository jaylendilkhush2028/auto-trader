"""Backlog idea #371172 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: long_n default -> 151.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371172
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: long_n default -> 151."
    source = "Sprint 12 variation of tested idea lap_81e4a6033182_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "TLT"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 120, 'n': 32, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'long_n': 151}
    overlays = ['atr_size', 'crash_vol']
