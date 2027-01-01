"""Backlog idea #381722 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 94 -> 75.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 381722
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 94 -> 75."
    source = "Sprint 16 variation of tested idea lap_b138bf48b3ff_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "SHY", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'LQD', 'n': 75, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
