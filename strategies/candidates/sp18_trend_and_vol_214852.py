"""Backlog idea #216431 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 150 -> 300; QQQ -> SSO; GLD -> SHY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216431
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 150 -> 300; QQQ -> SSO; GLD -> SHY."
    source = "Sprint 18 variation of tested idea lap_b5dea0206f62_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SSO", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 300, 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'long_n': 126}
    overlays = ['vol_target']
