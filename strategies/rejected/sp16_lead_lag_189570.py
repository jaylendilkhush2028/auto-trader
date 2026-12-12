"""Backlog idea #191149 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 16 (pairs_stat_arb) variation: XLK -> DIA; drop overlay market_trend; DIA -> TQQQ.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 191149
    family = "lead_lag"
    description = "lead_lag | sprint 16 (pairs_stat_arb) variation: XLK -> DIA; drop overlay market_trend; DIA -> TQQQ."
    source = "Sprint 16 variation of tested idea lap_de71c68b5f27_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "IEF", "DIA", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['crash_vol']
