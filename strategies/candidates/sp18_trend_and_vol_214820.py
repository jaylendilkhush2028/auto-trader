"""Backlog idea #216399 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 200 -> 300; add overlay crash_vol.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216399
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 200 -> 300; add overlay crash_vol."
    source = "Sprint 18 variation of tested idea lap_5cf4011fe7f5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SPY"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'on': 'QQQ', 'trend': 300, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = ['vol_target', 'crash_vol']
