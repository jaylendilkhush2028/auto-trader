"""Backlog idea #72368 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 7 (pairs_stat_arb) variation: DIA -> UPRO; UPRO -> TQQQ.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 72368
    family = "lead_lag"
    description = "lead_lag | sprint 7 (pairs_stat_arb) variation: DIA -> UPRO; UPRO -> TQQQ."
    source = "Sprint 1 variation of tested idea lap_921bb67e73ce_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "TLT", "TQQQ", "GLD", "DIA", "UPRO"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'leader': 'LQD', 'n': 355, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['crash_vol']
