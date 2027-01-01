"""Backlog idea #372919 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 240 -> 192.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372919
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 240 -> 192."
    source = "Sprint 12 variation of tested idea lap_2c5532b00222_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "QLD", "GLD", "DIA", "SPY"]
    trade_symbols = ["SPY", "GLD"]
    params = {'on': 'QQQ', 'n': 192, 'risk_on': ['SPY'], 'risk_off': ['GLD']}
    overlays = ['vol_target']
