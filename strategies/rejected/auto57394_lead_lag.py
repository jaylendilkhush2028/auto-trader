"""Backlog idea #57394 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | variation: TLT -> IEF; add overlay crash_vol.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57394
    family = "lead_lag"
    description = "lead_lag | variation: TLT -> IEF; add overlay crash_vol."
    source = "Sprint 1 variation of tested idea lap_2aaa8b34b4a8_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "IEF", "TLT", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['market_trend', 'crash_vol']
