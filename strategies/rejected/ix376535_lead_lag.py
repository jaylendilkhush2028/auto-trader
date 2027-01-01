"""Backlog idea #376535 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 158 -> 95.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376535
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 158 -> 95."
    source = "Sprint 16 variation of tested idea lap_bc96d0838fd6_lead_lag (rule: lead_lag)"
    symbols = ["EEM", "QQQ", "SHY", "TLT", "GLD", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'EEM', 'n': 95, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['crash_vol']
