"""Backlog idea #216139 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: SPY -> SSO; GLD -> IEF; trend 300 -> 450.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216139
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: SPY -> SSO; GLD -> IEF; trend 300 -> 450."
    source = "Sprint 18 variation of tested idea lap_1e172471b402_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "SHY", "GLD", "SSO", "IEF"]
    trade_symbols = []
    params = {'on': 'SPY', 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'trend': 450, 'n': 25}
    overlays = []
