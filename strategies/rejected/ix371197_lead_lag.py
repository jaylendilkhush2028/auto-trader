"""Backlog idea #371197 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: + chandelier exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371197
    family = "lead_lag"
    description = "lead_lag | slight adjustment: + chandelier exit."
    source = "Sprint 1 variation of tested idea lap_151fe1c86927_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'leader': 'LQD', 'n': 132, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['chandelier']
