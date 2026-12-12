"""Backlog idea #216252 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; SPY -> QLD; drop overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216252
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; SPY -> QLD; drop overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_5d2f1c6b97ab_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "QLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = ['vol_target']
