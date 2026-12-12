"""Backlog idea #216475 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; trend 150 -> 105; add overlay vol_target.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216475
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; trend 150 -> 105; add overlay vol_target."
    source = "Sprint 18 variation of tested idea lap_7df5794973ef_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 105, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}
    overlays = ['atr_size', 'vol_target']
