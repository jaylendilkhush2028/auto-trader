"""Backlog idea #216393 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: XLK -> QQQ; QQQ -> QLD; long_n 252 -> 126.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216393
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: XLK -> QQQ; QQQ -> QLD; long_n 252 -> 126."
    source = "Sprint 18 variation of tested idea lap_6cb5fe9b4b41_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "QQQ", "QLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 30, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'long_n': 126}
    overlays = ['atr_size']
