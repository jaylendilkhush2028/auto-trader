"""Backlog idea #373039 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 50 -> 40.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373039
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 50 -> 40."
    source = "Sprint 1 variation of tested idea lap_f69b4607d766_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "IEF", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['crash_vol', 'market_trend', 'vol_target']
