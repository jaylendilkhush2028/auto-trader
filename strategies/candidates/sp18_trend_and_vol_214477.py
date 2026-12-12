"""Backlog idea #216056 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 315; trend 200 -> 400; add overlay vol_target.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216056
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 315; trend 200 -> 400; add overlay vol_target."
    source = "Sprint 18 variation of tested idea lap_406f31a0ba15_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 400, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 315}
    overlays = ['crash_vol', 'vol_target']
