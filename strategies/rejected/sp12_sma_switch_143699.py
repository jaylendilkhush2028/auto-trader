"""Backlog idea #145278 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 12 (trend_following) variation: QQQ -> TQQQ.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 145278
    family = "sma_switch"
    description = "sma_switch | sprint 12 (trend_following) variation: QQQ -> TQQQ."
    source = "Sprint 12 variation of tested idea lap_bd992c53021a_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "UPRO", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = []
