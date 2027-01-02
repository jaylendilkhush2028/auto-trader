"""Backlog idea #517311 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 25 (pairs_stat_arb) variation: QQQ -> UPRO; UPRO -> TQQQ.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 517311
    family = "lead_lag"
    description = "lead_lag | sprint 25 (pairs_stat_arb) variation: QQQ -> UPRO; UPRO -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_e20aad25b285_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "UPRO", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
