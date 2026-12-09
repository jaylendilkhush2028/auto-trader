"""Backlog idea #44959 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 4 (pairs_stat_arb) variation: QQQ -> QLD.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44959
    family = "lead_lag"
    description = "lead_lag | sprint 4 (pairs_stat_arb) variation: QQQ -> QLD."
    source = "Sprint 1 variation of tested idea lap_2aaa8b34b4a8_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "IEF", "QLD"]
    trade_symbols = ["QLD", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['market_trend']
