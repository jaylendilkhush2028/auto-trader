"""Backlog idea #216086 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; XLK -> TQQQ.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216086
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; XLK -> TQQQ."
    source = "Sprint 18 variation of tested idea lap_0d73e4378a23_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['atr_size', 'vol_target']
