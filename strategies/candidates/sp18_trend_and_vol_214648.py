"""Backlog idea #216227 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 504; add overlay vol_target; GLD -> SHY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216227
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 504; add overlay vol_target; GLD -> SHY."
    source = "Sprint 18 variation of tested idea lap_6cb5fe9b4b41_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 30, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'long_n': 504}
    overlays = ['atr_size', 'vol_target']
