"""Backlog idea #216210 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 160 -> 240; trend 240 -> 360.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216210
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 160 -> 240; trend 240 -> 360."
    source = "Sprint 18 variation of tested idea lap_cf78a9373a80_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 360, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 158}
    overlays = ['crash_vol', 'atr_size']
