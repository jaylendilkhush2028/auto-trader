"""Backlog idea #516618 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 25 (pairs_stat_arb) variation: drop overlay crash_vol; SHY -> GLD; XLK -> TQQQ.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 516618
    family = "lead_lag"
    description = "lead_lag | sprint 25 (pairs_stat_arb) variation: drop overlay crash_vol; SHY -> GLD; XLK -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_908ef4fec955_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "SHY", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['market_trend']
