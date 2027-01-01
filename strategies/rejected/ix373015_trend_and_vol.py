"""Backlog idea #373015 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: trend 140 -> 175; + atr size exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373015
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: trend 140 -> 175; + atr size exit."
    source = "Sprint 15 variation of tested idea lap_e542c6816e83_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SMH"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 175, 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['GLD'], 'long_n': 126}
    overlays = ['vol_target', 'atr_size']
