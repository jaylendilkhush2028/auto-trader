"""Backlog idea #72161 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | sprint 7 (pairs_stat_arb) variation: n 158 -> 126; QQQ -> SMH; SMH -> TQQQ.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 72161
    family = "lead_lag"
    description = "lead_lag | sprint 7 (pairs_stat_arb) variation: n 158 -> 126; QQQ -> SMH; SMH -> TQQQ."
    source = "Sprint 7 variation of tested idea lap_921bb67e73ce_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "SMH", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['crash_vol']
