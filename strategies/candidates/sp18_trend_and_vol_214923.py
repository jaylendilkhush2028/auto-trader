"""Backlog idea #216502 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 20; n 20 -> 16.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216502
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 20; n 20 -> 16."
    source = "Sprint 18 variation of tested idea lap_d4ab2f89e3d5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'QQQ', 'trend': 200, 'n': 16, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}
    overlays = ['atr_size']
