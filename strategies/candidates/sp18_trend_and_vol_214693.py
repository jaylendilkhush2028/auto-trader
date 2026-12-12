"""Backlog idea #216272 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; long_n 252 -> 176; SPY -> IWM.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216272
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; long_n 252 -> 176; SPY -> IWM."
    source = "Sprint 18 variation of tested idea lap_5d2f1c6b97ab_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "IWM"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['IWM'], 'risk_off': ['GLD'], 'long_n': 176}
    overlays = ['market_trend', 'vol_target']
