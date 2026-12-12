"""Backlog idea #216380 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 20; add overlay vol_target.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216380
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 20; add overlay vol_target."
    source = "Sprint 18 variation of tested idea lap_5d2f1c6b97ab_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD']}
    overlays = ['market_trend', 'vol_target']
