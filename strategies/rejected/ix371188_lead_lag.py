"""Backlog idea #371188 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: + crash vol exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371188
    family = "lead_lag"
    description = "lead_lag | slight adjustment: + crash vol exit."
    source = "Sprint 16 variation of tested idea lap_b39ffb445682_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 48, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['market_trend', 'crash_vol']
