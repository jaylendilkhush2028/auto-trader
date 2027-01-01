"""Backlog idea #371100 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 40 -> 50; + vol target exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371100
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 40 -> 50; + vol target exit."
    source = "Sprint 1 variation of tested idea lap_83c7df4e60b8_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "TLT", "SPY", "IEF", "QQQ", "SHY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'leader': 'HYG', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['market_trend', 'vol_target']
