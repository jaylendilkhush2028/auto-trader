"""Backlog idea #371122 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 225 -> 360; + scale out exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371122
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 225 -> 360; + scale out exit."
    source = "Sprint 9 variation of tested idea lap_0c144ed6bc68_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "TQQQ", "GLD", "XLK", "SPY", "UPRO"]
    trade_symbols = ["UPRO", "GLD"]
    params = {'on': 'QQQ', 'n': 360, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}
    overlays = ['crash_vol', 'vol_target', 'scale_out']
