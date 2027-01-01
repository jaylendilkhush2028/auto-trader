"""Backlog idea #372937 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 126 -> 76.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372937
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 126 -> 76."
    source = "Sprint 1 variation of tested idea lap_bc96d0838fd6_lead_lag (rule: lead_lag)"
    symbols = ["EEM", "QQQ", "SHY", "TLT", "GLD", "SPY"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'leader': 'EEM', 'n': 76, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['crash_vol', 'vol_target']
