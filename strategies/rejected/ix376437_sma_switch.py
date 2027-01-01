"""Backlog idea #376437 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 352 -> 440; + market trend exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376437
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 352 -> 440; + market trend exit."
    source = "Sprint 12 variation of tested idea lap_b0e22abf55a0_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "GLD", "SPY"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'on': 'QQQ', 'n': 440, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol', 'market_trend']
