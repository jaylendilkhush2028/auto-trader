"""Backlog idea #374753 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 198 -> 248; + market trend exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374753
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 198 -> 248; + market trend exit."
    source = "Sprint 7 variation of tested idea lap_3cb1d6440d43_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "IEF", "SPY", "SSO"]
    trade_symbols = ["SSO", "IEF"]
    params = {'leader': 'LQD', 'n': 248, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['crash_vol', 'market_trend']
