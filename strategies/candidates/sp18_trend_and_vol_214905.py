"""Backlog idea #216484 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; n 40 -> 28; QQQ -> UPRO.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216484
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; n 40 -> 28; QQQ -> UPRO."
    source = "Sprint 18 variation of tested idea lap_61632fa88a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "UPRO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 28, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}
    overlays = ['atr_filter', 'vol_target']
