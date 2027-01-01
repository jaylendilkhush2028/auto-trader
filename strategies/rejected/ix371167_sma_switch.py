"""Backlog idea #371167 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 90 -> 72; + kelly exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371167
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 90 -> 72; + kelly exit."
    source = "Sprint 6 variation of tested idea lap_7dd30704c491_sma_switch (rule: sma_switch)"
    symbols = ["SPY", "TQQQ", "GLD", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'on': 'SPY', 'n': 72, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = ['atr_size', 'kelly']
