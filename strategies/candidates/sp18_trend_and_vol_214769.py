"""Backlog idea #216348 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay market_trend; XLK -> UPRO.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216348
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay market_trend; XLK -> UPRO."
    source = "Sprint 18 variation of tested idea lap_123b7201090a_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "UPRO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 32, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}
    overlays = ['atr_size', 'market_trend']
