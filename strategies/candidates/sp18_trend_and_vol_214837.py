"""Backlog idea #216416 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> SMH; n 30 -> 38; add overlay vol_target.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216416
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> SMH; n 30 -> 38; add overlay vol_target."
    source = "Sprint 18 variation of tested idea lap_8ca4f3008f85_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SMH"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 38, 'risk_on': ['SMH'], 'risk_off': ['GLD']}
    overlays = ['crash_vol', 'vol_target']
