"""Backlog idea #216261 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: XLK -> SMH; trend 200 -> 160.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216261
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: XLK -> SMH; trend 200 -> 160."
    source = "Sprint 18 variation of tested idea lap_6fb8ddf34c51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "SMH"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 160, 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
