"""Backlog idea #372984 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: + atr size exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372984
    family = "sma_switch"
    description = "sma_switch | slight adjustment: + atr size exit."
    source = "Sprint 12 variation of tested idea lap_25e337d41adc_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "TQQQ", "TLT", "IEF", "SHY", "UPRO"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'on': 'QQQ', 'n': 188, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}
    overlays = ['atr_size']
