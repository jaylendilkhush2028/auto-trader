"""Backlog idea #373013 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: + atr size exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373013
    family = "sma_switch"
    description = "sma_switch | slight adjustment: + atr size exit."
    source = "Sprint 15 variation of tested idea lap_bf28ae0b6770_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "GLD", "IWM", "DIA"]
    trade_symbols = ["DIA", "GLD"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['DIA'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
