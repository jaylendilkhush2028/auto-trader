"""Backlog idea #72049 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 7 (pairs_stat_arb) variation: QQQ -> QLD; SHY -> IEF; QLD -> TQQQ.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 72049
    family = "lead_lag"
    description = "lead_lag | sprint 7 (pairs_stat_arb) variation: QQQ -> QLD; SHY -> IEF; QLD -> TQQQ."
    source = "Sprint 7 variation of tested idea lap_981bb668d862_lead_lag (rule: lead_lag)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "QLD", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['crash_vol']
