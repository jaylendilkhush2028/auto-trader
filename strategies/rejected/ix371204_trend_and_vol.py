"""Backlog idea #371204 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: n 40 -> 50; + vol target exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371204
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: n 40 -> 50; + vol target exit."
    source = "Sprint 15 variation of tested idea lap_406f31a0ba15_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "SSO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['GLD'], 'long_n': 202}
    overlays = ['crash_vol', 'vol_target']
