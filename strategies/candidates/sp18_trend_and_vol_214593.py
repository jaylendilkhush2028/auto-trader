"""Backlog idea #216172 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; long_n 202 -> 404; QQQ -> UPRO.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216172
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; long_n 202 -> 404; QQQ -> UPRO."
    source = "Sprint 18 variation of tested idea lap_d4ab2f89e3d5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SHY", "UPRO"]
    trade_symbols = []
    params = {'on': 'QQQ', 'trend': 200, 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'long_n': 404}
    overlays = ['atr_size']
