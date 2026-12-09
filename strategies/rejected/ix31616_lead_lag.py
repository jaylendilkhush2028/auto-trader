"""Backlog idea #31616 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 79 -> 126; + market trend exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 31616
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 79 -> 126; + market trend exit."
    source = "Sprint 1 variation of tested idea lap_333878b2c459_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "SHY", "SSO", "TLT"]
    trade_symbols = ["SSO", "TLT"]
    params = {'leader': 'LQD', 'n': 126, 'risk_on': ['SSO'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['market_trend']
