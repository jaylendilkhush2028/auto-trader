"""Backlog idea #372943 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 120 -> 72; + atr size exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372943
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 120 -> 72; + atr size exit."
    source = "Sprint 9 variation of tested idea lap_bd992c53021a_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "UPRO", "SHY", "SPY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'on': 'QQQ', 'n': 72, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}
    overlays = ['market_trend', 'atr_size']
