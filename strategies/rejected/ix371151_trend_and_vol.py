"""Backlog idea #371151 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: long_n default -> 202; + breakeven exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371151
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: long_n default -> 202; + breakeven exit."
    source = "Sprint 15 variation of tested idea lap_940828a16b29_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 125, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 202}
    overlays = ['atr_size', 'breakeven']
