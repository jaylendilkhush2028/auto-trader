"""Backlog idea #216026 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: drop overlay vol_target; trend 200 -> 140.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216026
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: drop overlay vol_target; trend 200 -> 140."
    source = "Sprint 18 variation of tested idea lap_5cf4011fe7f5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'QQQ', 'trend': 140, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = []
