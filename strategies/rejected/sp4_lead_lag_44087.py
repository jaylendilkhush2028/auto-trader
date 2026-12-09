"""Backlog idea #44921 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 4 (pairs_stat_arb) variation: drop overlay market_trend.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44921
    family = "lead_lag"
    description = "lead_lag | sprint 4 (pairs_stat_arb) variation: drop overlay market_trend."
    source = "Sprint 4 variation of tested idea lap_b39ffb445682_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
