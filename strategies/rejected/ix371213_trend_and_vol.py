"""Backlog idea #371213 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | slight adjustment: + breakeven exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371213
    family = "trend_and_vol"
    description = "trend_and_vol | slight adjustment: + breakeven exit."
    source = "Sprint 15 variation of tested idea lap_5cf4011fe7f5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SMH"]
    trade_symbols = []
    params = {'on': 'QQQ', 'trend': 200, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = ['vol_target', 'breakeven']
