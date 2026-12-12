"""Backlog idea #216270 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 403 -> 604; add overlay market_trend; add overlay crash_vol.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216270
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 403 -> 604; add overlay market_trend; add overlay crash_vol."
    source = "Sprint 18 variation of tested idea lap_73066078e0fc_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 604}
    overlays = ['vol_target', 'market_trend', 'crash_vol']
