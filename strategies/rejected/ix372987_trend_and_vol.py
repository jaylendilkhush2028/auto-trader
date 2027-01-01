"""Backlog idea #372987 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: trend 100 -> 80; + atr filter exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372987
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: trend 100 -> 80; + atr filter exit."
    source = "Sprint 21 variation of tested idea lap_9fc5c22a407b_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "DIA"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 80, 'n': 40, 'risk_on': ['DIA'], 'risk_off': ['GLD'], 'long_n': 378}
    overlays = ['crash_vol', 'atr_filter']
