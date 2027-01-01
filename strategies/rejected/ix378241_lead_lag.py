"""Backlog idea #378241 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 62 -> 78.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378241
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 62 -> 78."
    source = "Sprint 10 variation of tested idea lap_e41b656b709a_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD", "TLT", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'leader': 'HYG', 'n': 78, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['market_trend', 'crash_vol']
