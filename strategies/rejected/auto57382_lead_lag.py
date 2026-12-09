"""Backlog idea #57382 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | variation: n 94 -> 141.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57382
    family = "lead_lag"
    description = "lead_lag | variation: n 94 -> 141."
    source = "Sprint 4 variation of tested idea lap_981bb668d862_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "TLT", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'leader': 'HYG', 'n': 141, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['crash_vol']
