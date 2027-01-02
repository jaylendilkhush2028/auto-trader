"""Backlog idea #517008 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 25 (pairs_stat_arb) variation: QQQ -> TQQQ; n 126 -> 63.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 517008
    family = "lead_lag"
    description = "lead_lag | sprint 25 (pairs_stat_arb) variation: QQQ -> TQQQ; n 126 -> 63."
    source = "Sprint 25 variation of tested idea lap_675cc1f95fde_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
