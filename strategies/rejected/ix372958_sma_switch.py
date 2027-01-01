"""Backlog idea #372958 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 188 -> 113.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372958
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 188 -> 113."
    source = "Sprint 6 variation of tested idea lap_4d7525c21941_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "GLD", "SPY", "SMH"]
    trade_symbols = ["SMH", "GLD"]
    params = {'on': 'QQQ', 'n': 113, 'risk_on': ['SMH'], 'risk_off': ['GLD']}
    overlays = ['vol_target', 'market_trend']
