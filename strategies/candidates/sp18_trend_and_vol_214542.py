"""Backlog idea #216121 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; QQQ -> IWM; long_n 252 -> 202.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216121
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; QQQ -> IWM; long_n 252 -> 202."
    source = "Sprint 18 variation of tested idea lap_241f0bf4db06_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "TLT", "IWM"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['IWM'], 'risk_off': ['TLT'], 'long_n': 202}
    overlays = ['vol_target']
