"""Backlog idea #62426 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 6 (trend_following) variation: QQQ -> TQQQ; SHY -> GLD.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 62426
    family = "sma_switch"
    description = "sma_switch | sprint 6 (trend_following) variation: QQQ -> TQQQ; SHY -> GLD."
    source = "Sprint 6 variation of tested idea lap_152e9b35a0d0_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "TLT", "SHY", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = []
