"""Backlog idea #216426 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; QQQ -> DIA.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216426
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; QQQ -> DIA."
    source = "Sprint 18 variation of tested idea lap_ad7df1e73a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SPY", "SHY", "DIA"]
    trade_symbols = ["DIA", "SHY"]
    params = {'on': 'QQQ', 'trend': 200, 'n': 40, 'risk_on': ['DIA'], 'risk_off': ['SHY']}
    overlays = ['crash_vol']
