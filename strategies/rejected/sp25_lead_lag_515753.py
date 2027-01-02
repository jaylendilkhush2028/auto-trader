"""Backlog idea #517497 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 25 (pairs_stat_arb) variation: XLK -> TQQQ; drop overlay market_trend.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 517497
    family = "lead_lag"
    description = "lead_lag | sprint 25 (pairs_stat_arb) variation: XLK -> TQQQ; drop overlay market_trend."
    source = "Sprint 25 variation of tested idea lap_de71c68b5f27_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['crash_vol']
