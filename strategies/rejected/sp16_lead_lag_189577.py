"""Backlog idea #191156 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 16 (pairs_stat_arb) variation: QQQ -> TQQQ.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 191156
    family = "lead_lag"
    description = "lead_lag | sprint 16 (pairs_stat_arb) variation: QQQ -> TQQQ."
    source = "Sprint 16 variation of tested idea lap_b138bf48b3ff_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "SHY", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'LQD', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
