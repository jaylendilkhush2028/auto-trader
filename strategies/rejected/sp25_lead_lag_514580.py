"""Backlog idea #516324 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 25 (pairs_stat_arb) variation: XLK -> SMH; SMH -> TQQQ.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 516324
    family = "lead_lag"
    description = "lead_lag | sprint 25 (pairs_stat_arb) variation: XLK -> SMH; SMH -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_77f08f9268e7_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "SPY", "XLK", "SMH", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'LQD', 'n': 106, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['crash_vol']
