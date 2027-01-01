"""Backlog idea #372972 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 252 -> 151; + atr filter exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372972
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 252 -> 151; + atr filter exit."
    source = "Sprint 6 variation of tested idea lap_332bcdf0a263_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "QLD", "GLD", "SPY"]
    trade_symbols = ["QLD", "GLD"]
    params = {'on': 'QQQ', 'n': 151, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = ['vol_target', 'crash_vol', 'atr_filter']
