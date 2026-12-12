"""Backlog idea #216428 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; n 20 -> 40; trend 100 -> 125.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216428
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; n 20 -> 40; trend 100 -> 125."
    source = "Sprint 18 variation of tested idea lap_9fd8765355db_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 125, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['SHY']}
    overlays = []
