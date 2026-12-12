"""Backlog idea #216440 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 125; GLD -> TLT; trend 125 -> 156.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216440
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 125; GLD -> TLT; trend 125 -> 156."
    source = "Sprint 18 variation of tested idea lap_9fc5c22a407b_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "TLT"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 156, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}
    overlays = ['crash_vol']
