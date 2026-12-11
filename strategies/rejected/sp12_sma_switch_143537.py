"""Backlog idea #145116 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 12 (trend_following) variation: drop overlay vol_target; add overlay crash_vol; QQQ -> TQQQ.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 145116
    family = "sma_switch"
    description = "sma_switch | sprint 12 (trend_following) variation: drop overlay vol_target; add overlay crash_vol; QQQ -> TQQQ."
    source = "Sprint 12 variation of tested idea lap_c936d83b14ce_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "UPRO", "GLD", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'on': 'QQQ', 'n': 175, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
