"""Backlog idea #372900 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 126 -> 202; + chandelier exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372900
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 126 -> 202; + chandelier exit."
    source = "Sprint 16 variation of tested idea lap_d5cc8d6f75fb_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "IEF", "SHY", "DIA", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'leader': 'LQD', 'n': 202, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['chandelier']
