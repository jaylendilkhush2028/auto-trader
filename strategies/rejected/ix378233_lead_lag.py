"""Backlog idea #378233 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: + atr filter exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378233
    family = "lead_lag"
    description = "lead_lag | slight adjustment: + atr filter exit."
    source = "Sprint 7 variation of tested idea lap_7d3adcabaf95_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "IEF", "SHY", "QQQ", "UPRO", "TLT", "GLD"]
    trade_symbols = ["UPRO", "GLD"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['kelly', 'crash_vol', 'atr_filter']
