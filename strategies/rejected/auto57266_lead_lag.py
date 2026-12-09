"""Backlog idea #57266 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | variation: n 316 -> 395.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57266
    family = "lead_lag"
    description = "lead_lag | variation: n 316 -> 395."
    source = "Sprint 1 variation of tested idea lap_921bb67e73ce_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "XLK", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'LQD', 'n': 395, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['crash_vol']
