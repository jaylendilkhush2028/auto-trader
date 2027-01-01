"""Backlog idea #374661 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: trend 200 -> 120.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374661
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: trend 200 -> 120."
    source = "Sprint 6 variation of tested idea lap_6fb8ddf34c51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "UPRO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 120, 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'long_n': 202}
    overlays = ['atr_size']
