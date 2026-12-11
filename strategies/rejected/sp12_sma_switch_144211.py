"""Backlog idea #145790 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 12 (trend_following) variation: n 150 -> 225; n 225 -> 158; QQQ -> TQQQ.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 145790
    family = "sma_switch"
    description = "sma_switch | sprint 12 (trend_following) variation: n 150 -> 225; n 225 -> 158; QQQ -> TQQQ."
    source = "Sprint 12 variation of tested idea lap_14c3876e14d3_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "TLT", "SPY", "IEF", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'on': 'QQQ', 'n': 158, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
