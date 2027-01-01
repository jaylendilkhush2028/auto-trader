"""Backlog idea #371260 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: + market trend exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371260
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: + market trend exit."
    source = "Sprint 21 variation of tested idea lap_b5dea0206f62_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "XLK"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 84, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 126}
    overlays = ['vol_target', 'market_trend']
