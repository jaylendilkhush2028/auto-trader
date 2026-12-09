"""Backlog idea #42257 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 3 (trend_following) variation: drop overlay crash_vol; QQQ -> TQQQ; n 150 -> 120.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 42257
    family = "sma_switch"
    description = "sma_switch | sprint 3 (trend_following) variation: drop overlay crash_vol; QQQ -> TQQQ; n 150 -> 120."
    source = "Sprint 3 variation of tested idea lap_b0e22abf55a0_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "GLD", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'on': 'QQQ', 'n': 120, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = []
