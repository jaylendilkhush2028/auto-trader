"""Backlog idea #372985 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 189 -> 151.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372985
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 189 -> 151."
    source = "Sprint 10 variation of tested idea lap_675cc1f95fde_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "GLD"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'leader': 'LQD', 'n': 151, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = []
