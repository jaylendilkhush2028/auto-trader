"""Backlog idea #371237 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 40 -> 50.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371237
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 40 -> 50."
    source = "Sprint 1 variation of tested idea lap_176574c3ec6e_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "TLT", "SPY", "SHY", "IEF", "IWM", "UPRO"]
    trade_symbols = ["UPRO", "IEF"]
    params = {'leader': 'HYG', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['market_trend']
