"""Backlog idea #216022 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay market_trend; add overlay vol_target; trend 200 -> 400.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216022
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay market_trend; add overlay vol_target; trend 200 -> 400."
    source = "Sprint 18 variation of tested idea lap_6fb8ddf34c51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 400, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['GLD']}
    overlays = ['atr_size', 'market_trend', 'vol_target']
