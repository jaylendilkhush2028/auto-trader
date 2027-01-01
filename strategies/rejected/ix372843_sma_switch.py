"""Backlog idea #372843 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 150 -> 240.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372843
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 150 -> 240."
    source = "Sprint 6 variation of tested idea lap_909d12743499_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "QLD", "GLD", "DIA"]
    trade_symbols = ["QLD", "GLD"]
    params = {'on': 'QQQ', 'n': 240, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
