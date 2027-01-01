"""Backlog idea #373011 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 38 -> 61.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373011
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 38 -> 61."
    source = "Sprint 10 variation of tested idea lap_f23c0910ce4b_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "UPRO"]
    trade_symbols = ["UPRO", "IEF"]
    params = {'leader': 'HYG', 'n': 61, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['kelly', 'crash_vol']
