"""Backlog idea #216251 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; n 40 -> 28; drop overlay vol_target.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216251
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; n 40 -> 28; drop overlay vol_target."
    source = "Sprint 18 variation of tested idea lap_d4ab2f89e3d5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'QQQ', 'trend': 200, 'n': 28, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}
    overlays = ['atr_size']
