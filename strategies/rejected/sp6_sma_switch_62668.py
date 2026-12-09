"""Backlog idea #62668 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 6 (trend_following) variation: GLD -> SHY; XLK -> TQQQ; drop overlay crash_vol.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 62668
    family = "sma_switch"
    description = "sma_switch | sprint 6 (trend_following) variation: GLD -> SHY; XLK -> TQQQ; drop overlay crash_vol."
    source = "Sprint 6 variation of tested idea lap_0c144ed6bc68_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "TQQQ", "GLD", "XLK", "SPY", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = []
