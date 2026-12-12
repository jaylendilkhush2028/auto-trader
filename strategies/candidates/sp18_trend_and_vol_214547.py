"""Backlog idea #216126 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; trend 200 -> 140; n 40 -> 32.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216126
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; trend 200 -> 140; n 40 -> 32."
    source = "Sprint 18 variation of tested idea lap_6fb8ddf34c51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 140, 'n': 32, 'risk_on': ['XLK'], 'risk_off': ['GLD']}
    overlays = ['atr_size', 'vol_target']
