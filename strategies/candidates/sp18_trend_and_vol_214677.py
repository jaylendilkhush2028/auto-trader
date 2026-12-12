"""Backlog idea #216256 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; trend 200 -> 250; SHY -> GLD.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216256
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; trend 200 -> 250; SHY -> GLD."
    source = "Sprint 18 variation of tested idea lap_d4ab2f89e3d5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'QQQ', 'trend': 250, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}
    overlays = ['atr_size']
