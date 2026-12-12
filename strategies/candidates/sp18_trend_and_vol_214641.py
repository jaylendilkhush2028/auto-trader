"""Backlog idea #216220 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; long_n 252 -> 315; SPY -> SMH.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216220
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; long_n 252 -> 315; SPY -> SMH."
    source = "Sprint 18 variation of tested idea lap_837528a76008_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "SMH"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 64, 'risk_on': ['SMH'], 'risk_off': ['GLD'], 'long_n': 315}
    overlays = ['vol_target']
