"""Backlog idea #216223 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay market_trend; trend 100 -> 125; QQQ -> UPRO.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216223
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay market_trend; trend 100 -> 125; QQQ -> UPRO."
    source = "Sprint 18 variation of tested idea lap_fd023814c4b5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "UPRO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 125, 'n': 25, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}
    overlays = ['atr_size', 'market_trend']
