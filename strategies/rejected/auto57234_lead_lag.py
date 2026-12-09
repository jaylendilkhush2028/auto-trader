"""Backlog idea #57234 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | variation: add overlay crash_vol.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57234
    family = "lead_lag"
    description = "lead_lag | variation: add overlay crash_vol."
    source = "Sprint 1 variation of tested idea lap_cf5d7b7fca19_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "TLT", "SPY", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['market_trend', 'crash_vol']
