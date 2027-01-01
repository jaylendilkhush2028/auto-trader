"""Backlog idea #371207 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: + vol target exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371207
    family = "lead_lag"
    description = "lead_lag | slight adjustment: + vol target exit."
    source = "Sprint 1 variation of tested idea lap_240ed1231f19_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "TLT", "GLD", "IEF"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'leader': 'LQD', 'n': 132, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['vol_target']
