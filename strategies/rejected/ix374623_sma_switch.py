"""Backlog idea #374623 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 150 -> 120; + atr size exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374623
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 150 -> 120; + atr size exit."
    source = "Sprint 3 variation of tested idea lap_bf28ae0b6770_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "GLD", "SPY", "XLY"]
    trade_symbols = ["XLY", "GLD"]
    params = {'on': 'QQQ', 'n': 120, 'risk_on': ['XLY'], 'risk_off': ['GLD']}
    overlays = ['vol_target', 'market_trend', 'atr_size']
