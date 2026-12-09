"""Backlog idea #61836 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 6 (trend_following) variation: QQQ -> IWM; IWM -> TQQQ.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 61836
    family = "sma_switch"
    description = "sma_switch | sprint 6 (trend_following) variation: QQQ -> IWM; IWM -> TQQQ."
    source = "Sprint 6 variation of tested idea lap_b0e22abf55a0_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "GLD", "SPY", "IWM", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
