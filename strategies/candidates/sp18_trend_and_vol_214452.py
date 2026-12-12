"""Backlog idea #216031 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay market_trend; n 10 -> 15; GLD -> SHY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216031
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay market_trend; n 10 -> 15; GLD -> SHY."
    source = "Sprint 18 variation of tested idea lap_22bf91dc218b_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 15, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'long_n': 403}
    overlays = ['atr_size', 'market_trend']
