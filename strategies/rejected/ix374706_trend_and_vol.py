"""Backlog idea #374706 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: trend 100 -> 125.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374706
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: trend 100 -> 125."
    source = "Sprint 6 variation of tested idea lap_a1c1360b556d_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "QQQ", "SMH", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 125, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
