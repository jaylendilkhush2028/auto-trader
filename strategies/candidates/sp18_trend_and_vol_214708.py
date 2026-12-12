"""Backlog idea #216287 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> IWM; IWM -> XLK.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216287
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> IWM; IWM -> XLK."
    source = "Sprint 18 variation of tested idea lap_ab230bf24a31_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "IWM", "XLK"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 320, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['GLD']}
    overlays = ['atr_filter']
