"""Backlog idea #44732 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 4 (pairs_stat_arb) variation: XLK -> TQQQ; IEF -> TLT.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44732
    family = "lead_lag"
    description = "lead_lag | sprint 4 (pairs_stat_arb) variation: XLK -> TQQQ; IEF -> TLT."
    source = "Sprint 1 variation of tested idea lap_e8b26db10700_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "SHY", "IEF", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['breakeven']
