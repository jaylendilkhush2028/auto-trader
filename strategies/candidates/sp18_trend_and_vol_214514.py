"""Backlog idea #216093 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> IWM; n 40 -> 32; trend 150 -> 120.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216093
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> IWM; n 40 -> 32; trend 150 -> 120."
    source = "Sprint 18 variation of tested idea lap_7df5794973ef_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "IWM"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 120, 'n': 32, 'risk_on': ['IWM'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
