"""Backlog idea #371176 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: + kelly exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371176
    family = "lead_lag"
    description = "lead_lag | slight adjustment: + kelly exit."
    source = "Sprint 10 variation of tested idea lap_9befb4e2155c_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD", "TLT"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'leader': 'HYG', 'n': 60, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['market_trend', 'crash_vol', 'kelly']
