"""Backlog idea #145270 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 12 (trend_following) variation: add overlay market_trend; QQQ -> TQQQ.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 145270
    family = "sma_switch"
    description = "sma_switch | sprint 12 (trend_following) variation: add overlay market_trend; QQQ -> TQQQ."
    source = "Sprint 12 variation of tested idea lap_b0e22abf55a0_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "GLD", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol', 'market_trend']
