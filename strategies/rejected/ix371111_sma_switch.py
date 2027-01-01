"""Backlog idea #371111 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: + atr size exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371111
    family = "sma_switch"
    description = "sma_switch | slight adjustment: + atr size exit."
    source = "Sprint 6 variation of tested idea lap_a8d09a0e4550_sma_switch (rule: sma_switch)"
    symbols = ["SPY", "QQQ", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'on': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['vol_target', 'market_trend', 'atr_size']
