"""Backlog idea #379935 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 120 -> 192.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 379935
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 120 -> 192."
    source = "Sprint 3 variation of tested idea lap_b0e22abf55a0_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "GLD", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'on': 'QQQ', 'n': 192, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = []
