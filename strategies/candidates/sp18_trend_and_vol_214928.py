"""Backlog idea #216507 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay market_trend; trend 150 -> 300; long_n 252 -> 126.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216507
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay market_trend; trend 150 -> 300; long_n 252 -> 126."
    source = "Sprint 18 variation of tested idea lap_7df5794973ef_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 300, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 126}
    overlays = ['atr_size', 'market_trend']
