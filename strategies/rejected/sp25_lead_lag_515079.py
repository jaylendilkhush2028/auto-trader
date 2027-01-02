"""Backlog idea #516823 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 25 (pairs_stat_arb) variation: QQQ -> TQQQ; IEF -> TLT.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 516823
    family = "lead_lag"
    description = "lead_lag | sprint 25 (pairs_stat_arb) variation: QQQ -> TQQQ; IEF -> TLT."
    source = "Sprint 25 variation of tested idea lap_240ed1231f19_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "TLT", "GLD", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = []
