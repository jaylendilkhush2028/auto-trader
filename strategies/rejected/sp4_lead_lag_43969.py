"""Backlog idea #44803 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 4 (pairs_stat_arb) variation: n 40 -> 20; XLK -> TQQQ; IEF -> GLD.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44803
    family = "lead_lag"
    description = "lead_lag | sprint 4 (pairs_stat_arb) variation: n 40 -> 20; XLK -> TQQQ; IEF -> GLD."
    source = "Sprint 1 variation of tested idea lap_e8b26db10700_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "SHY", "IEF", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['breakeven']
