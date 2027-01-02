"""Backlog idea #516433 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 25 (pairs_stat_arb) variation: IEF -> GLD; QQQ -> TQQQ; n 40 -> 50.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 516433
    family = "lead_lag"
    description = "lead_lag | sprint 25 (pairs_stat_arb) variation: IEF -> GLD; QQQ -> TQQQ; n 40 -> 50."
    source = "Sprint 25 variation of tested idea lap_b39ffb445682_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['market_trend']
