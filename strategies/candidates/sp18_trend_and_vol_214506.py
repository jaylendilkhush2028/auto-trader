"""Backlog idea #216085 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; trend 100 -> 200.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216085
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; trend 100 -> 200."
    source = "Sprint 18 variation of tested idea lap_8ca4f3008f85_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 30, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}
    overlays = ['crash_vol']
