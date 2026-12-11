"""Backlog idea #157504 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 13 (pairs_stat_arb) variation: QQQ -> SSO; SSO -> TQQQ.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 157504
    family = "lead_lag"
    description = "lead_lag | sprint 13 (pairs_stat_arb) variation: QQQ -> SSO; SSO -> TQQQ."
    source = "Sprint 13 variation of tested idea lap_151fe1c86927_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "SSO", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
