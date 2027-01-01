"""Backlog idea #371242 (sma_cross). Generated from research/backlog.jsonl.

sma_cross | slight adjustment: + scale out exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371242
    family = "sma_cross"
    description = "sma_cross | slight adjustment: + scale out exit."
    source = "Sprint 6 variation of tested idea lap_050ea373846f_sma_cross (rule: sma_cross)"
    symbols = ["XLY", "SPY"]
    trade_symbols = ["XLY"]
    params = {'fast': 50, 'slow': 200}
    overlays = ['atr_filter', 'crash_vol', 'scale_out']
