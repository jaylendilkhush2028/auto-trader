"""Backlog idea #374676 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: + kelly exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374676
    family = "lead_lag"
    description = "lead_lag | slight adjustment: + kelly exit."
    source = "Sprint 16 variation of tested idea lap_25bf6d401169_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "IEF", "SMH", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['market_trend', 'kelly']
