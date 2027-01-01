"""Backlog idea #372921 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | slight adjustment: + atr size exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372921
    family = "lead_lag"
    description = "lead_lag | slight adjustment: + atr size exit."
    source = "Sprint 22 variation of tested idea lap_de71c68b5f27_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "IEF", "SMH"]
    trade_symbols = ["SMH", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['crash_vol', 'market_trend', 'vol_target', 'atr_size']
