"""Backlog idea #62359 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 6 (trend_following) variation: QQQ -> UPRO; UPRO -> TQQQ.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 62359
    family = "sma_switch"
    description = "sma_switch | sprint 6 (trend_following) variation: QQQ -> UPRO; UPRO -> TQQQ."
    source = "Sprint 6 variation of tested idea lap_14c3876e14d3_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "TLT", "SPY", "IEF", "GLD", "UPRO", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
