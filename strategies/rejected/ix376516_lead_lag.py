"""Backlog idea #376516 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: + scale out exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376516
    family = "lead_lag"
    description = "lead_lag | slight adjustment: + scale out exit."
    source = "Sprint 19 variation of tested idea lap_675cc1f95fde_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "SSO", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['scale_out']
