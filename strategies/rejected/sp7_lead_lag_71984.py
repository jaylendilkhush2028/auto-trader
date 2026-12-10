"""Backlog idea #71984 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 7 (pairs_stat_arb) variation: drop overlay crash_vol; XLK -> TQQQ; n 50 -> 40.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 71984
    family = "lead_lag"
    description = "lead_lag | sprint 7 (pairs_stat_arb) variation: drop overlay crash_vol; XLK -> TQQQ; n 50 -> 40."
    source = "Sprint 7 variation of tested idea lap_f69b4607d766_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['market_trend']
