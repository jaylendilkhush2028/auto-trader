"""Backlog idea #56454 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 316 -> 190.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 56454
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 316 -> 190."
    source = "Sprint 1 variation of tested idea lap_921bb67e73ce_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "XLK", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'LQD', 'n': 190, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['crash_vol']
