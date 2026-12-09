"""Backlog idea #57230 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | variation: add overlay market_trend; n 158 -> 111.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57230
    family = "lead_lag"
    description = "lead_lag | variation: add overlay market_trend; n 158 -> 111."
    source = "Sprint 1 variation of tested idea lap_333878b2c459_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "SHY", "TQQQ", "SPY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'LQD', 'n': 111, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['market_trend']
