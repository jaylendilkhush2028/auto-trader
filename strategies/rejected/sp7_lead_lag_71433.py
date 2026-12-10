"""Backlog idea #71433 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 7 (pairs_stat_arb) variation: XLK -> TQQQ; drop overlay market_trend.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 71433
    family = "lead_lag"
    description = "lead_lag | sprint 7 (pairs_stat_arb) variation: XLK -> TQQQ; drop overlay market_trend."
    source = "Sprint 7 variation of tested idea lap_e90a107a2c38_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "SPY", "IEF", "QLD", "XLK", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
