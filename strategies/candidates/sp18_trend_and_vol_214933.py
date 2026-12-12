"""Backlog idea #216512 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 176; add overlay market_trend; long_n 176 -> 141.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216512
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 176; add overlay market_trend; long_n 176 -> 141."
    source = "Sprint 18 variation of tested idea lap_9fd8765355db_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 141}
    overlays = ['market_trend']
