"""Backlog idea #371203 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 106 -> 64.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371203
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 106 -> 64."
    source = "Sprint 7 variation of tested idea lap_77f08f9268e7_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "SPY", "XLK", "SMH"]
    trade_symbols = ["SMH", "TLT"]
    params = {'leader': 'LQD', 'n': 64, 'risk_on': ['SMH'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['crash_vol']
