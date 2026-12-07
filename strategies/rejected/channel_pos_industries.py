"""Backlog idea #831 (channel_position). Generated from research/backlog.jsonl.

Exposure = position inside the 6-month high-low channel when in the upper half, weekly on 10 industry ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 831
    family = "channel_position"
    description = "Exposure = position inside the 6-month high-low channel when in the upper half, weekly on 10 industry ETFs."
    source = "Clenow, 'Following the Trend' (2013): channel position as exposure"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {}
    overlays = []
