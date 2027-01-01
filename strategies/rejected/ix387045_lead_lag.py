"""Backlog idea #387045 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: + breakeven exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 387045
    family = "lead_lag"
    description = "lead_lag | slight adjustment: + breakeven exit."
    source = "Sprint 16 variation of tested idea lap_7d3adcabaf95_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "IEF", "SHY", "QQQ", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['kelly', 'crash_vol', 'breakeven']
