"""Backlog idea #371192 (sma_band). Generated from research/backlog.jsonl.

sma_band | slight adjustment: band 0.01 -> 0.0125.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371192
    family = "sma_band"
    description = "sma_band | slight adjustment: band 0.01 -> 0.0125."
    source = "Sprint 12 variation of tested idea lap_503d659111fb_sma_band (rule: sma_band)"
    symbols = ["XLY", "SPY"]
    trade_symbols = ["XLY"]
    params = {'n': 175, 'band': 0.0125}
    overlays = ['crash_vol']
