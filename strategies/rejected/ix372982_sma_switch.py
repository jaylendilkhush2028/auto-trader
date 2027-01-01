"""Backlog idea #372982 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: + atr filter exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372982
    family = "sma_switch"
    description = "sma_switch | slight adjustment: + atr filter exit."
    source = "Sprint 6 variation of tested idea lap_31524af954e7_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "QLD", "GLD", "SHY"]
    trade_symbols = ["QLD", "SHY"]
    params = {'on': 'QQQ', 'n': 168, 'risk_on': ['QLD'], 'risk_off': ['SHY']}
    overlays = ['atr_size', 'atr_filter']
