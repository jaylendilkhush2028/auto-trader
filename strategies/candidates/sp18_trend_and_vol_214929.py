"""Backlog idea #216508 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; add overlay vol_target; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216508
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; add overlay vol_target; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_fd023814c4b5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "TLT"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 25, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}
    overlays = ['atr_size', 'vol_target', 'market_trend']
