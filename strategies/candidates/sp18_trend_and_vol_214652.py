"""Backlog idea #216231 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 20; QQQ -> IWM; trend 200 -> 300.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216231
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 20; QQQ -> IWM; trend 200 -> 300."
    source = "Sprint 18 variation of tested idea lap_241f0bf4db06_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "IWM"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 300, 'n': 20, 'risk_on': ['IWM'], 'risk_off': ['GLD']}
    overlays = ['vol_target']
