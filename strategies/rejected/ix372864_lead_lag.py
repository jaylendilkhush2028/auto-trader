"""Backlog idea #372864 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 28 -> 35; + kelly exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372864
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 28 -> 35; + kelly exit."
    source = "Sprint 16 variation of tested idea lap_2aaa8b34b4a8_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "IEF", "IWM", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 35, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['crash_vol', 'market_trend', 'kelly']
