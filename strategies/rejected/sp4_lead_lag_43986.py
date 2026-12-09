"""Backlog idea #44820 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 4 (pairs_stat_arb) variation: IEF -> GLD; drop overlay market_trend; GLD -> IEF.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44820
    family = "lead_lag"
    description = "lead_lag | sprint 4 (pairs_stat_arb) variation: IEF -> GLD; drop overlay market_trend; GLD -> IEF."
    source = "Sprint 4 variation of tested idea lap_83c7df4e60b8_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "TLT", "SPY", "IEF", "GLD"]
    trade_symbols = ["XLK", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
