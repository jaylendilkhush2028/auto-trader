"""Backlog idea #378193 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: n 40 -> 64.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378193
    family = "lead_lag"
    description = "lead_lag | slight adjustment: n 40 -> 64."
    source = "Sprint 16 variation of tested idea lap_e41b656b709a_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD", "TLT", "UPRO"]
    trade_symbols = ["UPRO", "IEF"]
    params = {'leader': 'HYG', 'n': 64, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['market_trend', 'crash_vol']
