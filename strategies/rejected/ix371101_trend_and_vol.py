"""Backlog idea #371101 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: n 40 -> 32; + crash vol exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371101
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: n 40 -> 32; + crash vol exit."
    source = "Sprint 12 variation of tested idea lap_61632fa88a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "QLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 175, 'n': 32, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = ['atr_filter', 'crash_vol']
