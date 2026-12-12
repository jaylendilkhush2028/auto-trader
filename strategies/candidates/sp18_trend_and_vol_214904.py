"""Backlog idea #216483 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> IEF; trend 100 -> 50; XLK -> UPRO.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216483
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> IEF; trend 100 -> 50; XLK -> UPRO."
    source = "Sprint 18 variation of tested idea lap_0d73e4378a23_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "IEF", "UPRO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 50, 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}
    overlays = ['atr_size']
