"""Backlog idea #57587 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | variation: GLD -> SHY; n 20 -> 10.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57587
    family = "lead_lag"
    description = "lead_lag | variation: GLD -> SHY; n 20 -> 10."
    source = "Sprint 1 variation of tested idea lap_e8b26db10700_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "SHY", "IEF", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'HYG', 'n': 10, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['breakeven']
