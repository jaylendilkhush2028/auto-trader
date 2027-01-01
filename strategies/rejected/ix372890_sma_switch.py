"""Backlog idea #372890 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 420 -> 336.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372890
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 420 -> 336."
    source = "Sprint 15 variation of tested idea lap_1c43920b29c6_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "TQQQ", "GLD", "XLK", "SPY", "QLD"]
    trade_symbols = ["QLD", "GLD"]
    params = {'on': 'QQQ', 'n': 336, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = ['crash_vol', 'scale_out']
