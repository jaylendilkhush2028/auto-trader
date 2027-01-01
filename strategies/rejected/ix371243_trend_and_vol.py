"""Backlog idea #371243 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: + crash vol exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371243
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: + crash vol exit."
    source = "Sprint 3 variation of tested idea lap_2f9a9f05585b_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "IEF", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 105, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = ['vol_target', 'crash_vol']
