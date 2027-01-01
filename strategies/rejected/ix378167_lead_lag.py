"""Backlog idea #378167 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 40 -> 64.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378167
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 40 -> 64."
    source = "Sprint 1 variation of tested idea lap_2aaa8b34b4a8_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "IEF", "TLT", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'leader': 'HYG', 'n': 64, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['market_trend']
