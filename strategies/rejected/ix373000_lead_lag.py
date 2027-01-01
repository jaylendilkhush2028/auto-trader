"""Backlog idea #373000 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 192 -> 115.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373000
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 192 -> 115."
    source = "Sprint 10 variation of tested idea lap_7c3bddbc189c_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "SHY", "SPY"]
    trade_symbols = ["XLK", "SHY"]
    params = {'leader': 'HYG', 'n': 115, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['crash_vol']
