"""Backlog idea #659 (channel_position). Generated from research/backlog.jsonl.

Exposure = position inside the 6-month high-low channel when in the upper half, weekly (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 659
    family = "channel_position"
    description = "Exposure = position inside the 6-month high-low channel when in the upper half, weekly (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Clenow, 'Following the Trend' (2013): channel position as exposure"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
