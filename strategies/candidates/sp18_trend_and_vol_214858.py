"""Backlog idea #216437 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: XLK -> UPRO; GLD -> TLT; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216437
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: XLK -> UPRO; GLD -> TLT; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_0d73e4378a23_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "UPRO", "TLT"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['TLT']}
    overlays = ['atr_size', 'market_trend']
