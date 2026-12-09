"""Backlog idea #57615 (lead_lag). Generated from research/backlog.jsonl.

lead_lag | variation: add overlay vol_target; n 158 -> 198; drop overlay vol_target.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57615
    family = "lead_lag"
    description = "lead_lag | variation: add overlay vol_target; n 158 -> 198; drop overlay vol_target."
    source = "Sprint 1 variation of tested idea lap_333878b2c459_lead_lag (rule: lead_lag)"
    symbols = ["LQD", "QQQ", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'LQD', 'n': 198, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
