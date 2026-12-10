"""Backlog idea #72721 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 7 (pairs_stat_arb) variation: QQQ -> TQQQ; n 126 -> 101.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 72721
    family = "lead_lag"
    description = "lead_lag | sprint 7 (pairs_stat_arb) variation: QQQ -> TQQQ; n 126 -> 101."
    source = "Sprint 7 variation of tested idea lap_240ed1231f19_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "TLT", "GLD", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
