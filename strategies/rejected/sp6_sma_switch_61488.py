"""Backlog idea #61488 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 6 (trend_following) variation: XLK -> SSO; SSO -> TQQQ.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 61488
    family = "sma_switch"
    description = "sma_switch | sprint 6 (trend_following) variation: XLK -> SSO; SSO -> TQQQ."
    source = "Sprint 6 variation of tested idea lap_f9d329550781_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "TQQQ", "SHY", "XLK", "SPY", "SSO"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = ['crash_vol']
