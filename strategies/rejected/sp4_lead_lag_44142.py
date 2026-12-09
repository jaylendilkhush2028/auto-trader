"""Backlog idea #44976 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 4 (pairs_stat_arb) variation: drop overlay market_trend; IEF -> TLT; XLK -> QLD.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44976
    family = "lead_lag"
    description = "lead_lag | sprint 4 (pairs_stat_arb) variation: drop overlay market_trend; IEF -> TLT; XLK -> QLD."
    source = "Sprint 4 variation of tested idea lap_f69b4607d766_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "IEF", "TLT", "QLD"]
    trade_symbols = ["QLD", "TLT"]
    params = {'leader': 'HYG', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['crash_vol']
